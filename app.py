# This file creates a simple web-based voice assistant that helps with the privacy questions
# The python speech recognition is used to convert voice to text and performs fuzzy matching for identifying the privacy related intents

# Some parts of the code were inspired by:
#https://www.gradio.app/guides/real-time-speech-recognition

# The parts on fuzzy matching were inspired by:
#https://medium.com/@bravekjh/unlocking-the-power-of-fuzzy-matching-in-python-a-practical-guide-ec37ebd8f3eb


import gradio as gr
import speech_recognition as sr
from gtts import gTTS
import uuid
import difflib
import os
import random

# imports the intents file
from privacy_gen_ai_intents import VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS

# creates the folder for audio responses
os.makedirs("responses", exist_ok=True)

# this manages the confirmations for responses
conversation_state = { "awaiting_response_to": None }

# this sets up the text-to-speech
def speak_text(text):
    tts = gTTS(text)
    filename = f"response_{uuid.uuid4().hex}.mp3"
    filepath = os.path.join("responses", filename)
    tts.save(filepath)
    return filepath

# this performs fuzzy matching by matching the speech to intents
# it compares the spoken text to the keywords in the dictionary
def match_intent(user_text):
    user_text = user_text.lower()
    best_score = 0
    best_intent = None
    for intent, data in VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS.items():
        if "keywords" in data:
            for keyword in data["keywords"]:
                ratio = difflib.SequenceMatcher(None, keyword, user_text).ratio()
                if ratio > best_score:
                    best_score = ratio
                    best_intent = intent
    return best_intent if best_score > 0.6 else "fallback_intent"

# this is for the microphone input and converting it to text, from the user
# matches their intent, and returns the appropriate hardcoded response.
def handle_input_audio(file_path):
    recogniser = sr.Recognizer()
    with sr.AudioFile(file_path) as source:
        audio = recogniser.record(source)

    try:
        user_text = recogniser.recognize_google(audio)
        print("You said:", user_text)
        # checks for the confirmation state 
        if conversation_state["awaiting_response_to"] is not None:
            previous_intent = conversation_state["awaiting_response_to"]
             # checks if there are follow-up responses
            follow_up_logic = VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS[previous_intent].get("follow_up_responses", {})
            conversation_state["awaiting_response_to"] = None
            
            # determines the next intent based on the user response
            user_response_lower = user_text.lower()
            next_intent_key = None
            
            if user_response_lower in ["yes", "yeah", "sure"]:
                next_intent_key = follow_up_logic.get("yes")
            elif user_response_lower in ["no", "nope", "not really"]:
                next_intent_key = follow_up_logic.get("no")
            elif "read it out now" in user_response_lower or "read it out" in user_response_lower:
                next_intent_key = follow_up_logic.get("read it out now")
            elif "send to email" in user_response_lower or "email" in user_response_lower:
                next_intent_key = follow_up_logic.get("send to email")
            # handles follow-ups
            elif "delete" in user_response_lower or "remove" in user_response_lower:
                next_intent_key = follow_up_logic.get("delete")
            elif "review" in user_response_lower or "tell me more" in user_response_lower:
                next_intent_key = follow_up_logic.get("review")
            elif "summary" in user_response_lower or "go straight" in user_response_lower:
                next_intent_key = follow_up_logic.get("go straight to the summary")
            elif "tell me more" in user_response_lower:
                next_intent_key = follow_up_logic.get("tell me more")
            elif "manage" in user_response_lower:
                next_intent_key = follow_up_logic.get("manage")
            elif "another question" in user_response_lower:
                next_intent_key = follow_up_logic.get("another question")
            elif "confirm" in user_response_lower or "proceed" in user_response_lower:
                next_intent_key = follow_up_logic.get("yes")
            else:
                next_intent_key = "fallback_intent"
            
            if next_intent_key in VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS:
                next_intent_data = VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS[next_intent_key]
                response_text = random.choice(next_intent_data["response"])
                if "follow_up_responses" in next_intent_data:
                    conversation_state["awaiting_response_to"] = next_intent_key
                return response_text, speak_text(response_text)
            else:

                return next_intent_key, speak_text(next_intent_key)
        # when there is no conversation state continue with the normal intent matching
        else:
            matched_intent = match_intent(user_text)
            intent_data = VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS.get(matched_intent)
            # this is for extracting the number from user for the data retention period
            if matched_intent == "provide_retention_period_intent":
                retention_period = user_text
                response_text = random.choice(intent_data["response"]).format(retention_period=retention_period)
            else:
                response_text = random.choice(intent_data["response"])
                
            if "follow_up" in intent_data:
                response_text += " " + intent_data["follow_up"]
                
            # checks only the follow-up responses to set the state
            if "follow_up_responses" in intent_data:
                conversation_state["awaiting_response_to"] = matched_intent
            return response_text, speak_text(response_text)   
    except sr.UnknownValueError:
        msg = "Sorry, I couldn't understand that. Could you try again?"
        return msg, speak_text(msg)
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        return error_msg, speak_text(error_msg)
    
 # this is for the gradio (Frontend) set up
 # the part was insipired by: https://www.gradio.app/docs/gradio/blocks
with gr.Blocks() as demo:
    gr.Markdown("## Privacy Voice Assistant – Generative AI Prototype")
    gr.Markdown("Speak to ask about your data, privacy, or recordings. I’ll help you manage your privacy and data.")
    with gr.Row():
        mic_input = gr.Audio(sources=["microphone"], type="filepath", label="🎙️ Speak Now")
        #makes this a truly voice-only experience for your user study
        response_output = gr.Textbox(label="VUI Response", interactive=False, visible=False)
        audio_output = gr.Audio(label="VUI Voice Response", autoplay=True, interactive=False)
    
    mic_input.change(fn=handle_input_audio, inputs=mic_input, outputs=[response_output, audio_output])
    
demo.launch()
    



