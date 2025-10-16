# This file contains a list of all the possible intents (Simulated recordings) to be spoken by the User and the Voice User Interface
# It follows the Wizard of OZ prototype method by simulating the Gen AI implementation for conversational and intelligent responses to 
# provide transparency and control to the user the same way a VUI integrated with Gen AI would address the concerns

# Google Gemini was used for generating the intelligent responses that were converted from the baseline prototype to this VUI prototype

VUI_PROTOTYPE_PRIVACY_GENAI_INTENTS = {
    "onboarding_intent": {
        "keywords": ["start", "begin", "wake up", "hello", "hi", "hey"],
        "response": [
            "Hello! I’m your Privacy VUI. To get started, I can give you a quick summary of my privacy policy. Would you like to hear it now?",
        ],
    },
    "summarise_privacy_policy_intent": {
        "keywords": ["privacy policy", "summarise policy", "yes", "i want to hear it", "i would like to hear the privacy policy", "yes please", " i would like to hear"],
        "response": [
            "Sure. Here's a quick summary: I only collect the data you provide to improve my service. I will not share your data, and you have the power to manage or delete it whenever you want. Based on that, do you accept these terms?",
            "Absolutely. The key points are: I use your voice recordings to provide better responses for you, I never share your data, and you can view or delete it at any time. With that in mind, do you accept these terms?"
        ],
        "follow_up_responses": {
            "yes": "confirm_policy_agreement_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "confirm_policy_agreement_intent": {
        "keywords": ["yes", "i agree", "sounds good", "i accept"],
        "response": [
            "Great! You’re all set. Feel free to ask me any questions about your privacy or data anytime.",
            "Thanks for agreeing! I’m here to help you with privacy settings and any questions you might have."
        ],
    },
   "data_usage_intent": {
        "keywords": ["how is my data used", "data usage", "why is my data used", "data processing", "How is my data used?"],
        "response": [
            "Your voice data is used to help me learn and improve my responses for you, specifically. For example, I've noticed you frequently ask me to create shopping lists. By analysing those past recordings, I can better anticipate and understand future requests, like 'add milk to my list.' This makes my help more personalised and efficient. Would you like me to explain that in a simpler way?",
            "Your data helps me learn your preferences and speech patterns to give you more accurate responses. Would you like a simpler explanation?"
        ],
        "follow_up_responses": {
            "yes": "explain_data_usage_simply_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "explain_data_usage_simply_intent": {
        "keywords": ["explain in a simpler way", "simpler way", "break it down", "explain again", "please explain in an easier way"],
        "response": [
            "Think of it like this: every time you talk to me, it's like a small lesson. Your voice commands teach me your preferences and how you speak. The more we talk, the better I get at understanding what you need and providing a more helpful response, just for you."
        ]
    },
    "data_classification_intent": {
        "keywords": ["last recording", "last recording collected", "how can i access my last recording"],
        "response": [
           "I've just finished a security scan of your recent recordings. I found one from July 28th where you mentioned your home address. Based on my analysis, this is classified as sensitive personal data. For your privacy and control, I recommend you either review or delete this recording. What would you like to do?"
        ],
        "follow_up": "You can say 'review it' or 'delete it'.",
        "follow_up_responses": {
            "review": "review_data_intent",
            "delete": "delete_sensitive_recordings_intent"
        }
    },
    "review_data_intent": {
        "keywords": ["review it", "review my data", "tell me more"],
        "response": [
            "This recording contains your home address. I can give you more details or you can simply delete it to protect your privacy. What would you like to do?",
            "The personal data is your home address. This is not used to identify you, but to provide location-based services. You have the option to delete it if you wish. What would you like to do?"
        ],
    },
    "confirm_delete_intent": {
        "keywords": ["yes", "confirm", "proceed"],
        "response": [
            "Sensitive data deleted successfully. Your privacy is a priority.",
            "Your sensitive data has been permanently removed."
        ],
    },
    "data_access_intent": {
        "keywords": ["how to access my recordings","summarise my recordings" "view my data", "recordings summary", "what do my recordings say", "how to access my recordings", "view my recordings", "how can i access my recordings"],
        "response": [
            "I've analysed your most recent recordings and have a summary ready. I've classified them into three main topics: shopping lists, calendar reminders, and smart home commands. The summary is a bit detailed. Would you like me to go to the summary now, or should I send it to your email address?"
        ],
        "follow_up_responses": {
           "go straight to the summary": "Your summary shows you have three recordings: one is a shopping list from last Tuesday, a calendar reminder for your dentist appointment on Friday, and a smart home command to turn off your lights. I've also identified a recording that contains sensitive information, specifically your home address. Would you like me to delete that recording, or would you like to review it first?",
           "more details": "Which topic would you like more details on? You can say shopping lists, calendar reminders, or smart home commands.",
           "send to email": "send_summary_to_email_intent"
        },
        "follow_up": "You can also ask me to delete any sensitive recordings if you want."
    },
    "delete_sensitive_recordings_intent": {
        "keywords": ["delete sensitive recordings", "remove private recordings", "erase sensitive data", "delete recordings", "delete a recording", "delete an unwanted recording"],
        "response": [
            "I have found three recordings that contain sensitive information, including your home address and a credit card number mentioned last Tuesday. Do you want me to delete all of these recordings for you now?"
        ],
       "follow_up_responses": {
            "yes": "confirm_delete_intent",
            "no": "Okay, I will not delete them. What else can I help you with?"
        }
    },
    "set_data_retention_intent": {
        "keywords": ["retain data", "data retention", "keep data", "how long do you keep my data", "how long do you access my data"],
        "response": [
            "You can set a custom data retention period for your recordings. For example, you can say, 'keep my data for 30 days.' What would you like to set your retention period to?",
            "How long would you like me to retain your data? Please specify a duration like 'one week' or '30 days'."
        ],
    },
    "provide_retention_period_intent": {
        "keywords": ["30 days", "one year", "one week", "2 months"],
        "response": [
            "Got it, your data will be retained for {retention_period}. Would you like to confirm this setting?",
            "Retention period set to {retention_period}. Would you like to save this setting?"
        ],
    },
    "confirm_retention_intent": {
        "keywords": ["yes", "save", "confirm"],
        "response": [
            "Great! Your data retention period is now saved.",
            "Retention period confirmed and saved."
        ],
    },
    "data_storage_intent": {
        "keywords": ["where is my data stored", "data storage location", "where are my recordings", "data stored", "where is my data", "data location"],
        "response": [
            "Your data is stored securely on our cloud servers. To keep it safe, we use encryption for all recordings and transcripts.",
            "Your data is encrypted and stored in our secure data centers."
        ],
        "follow_up": "Would you like to know more about how we protect access to your data?",
        "follow_up_responses": {
            "yes": "data_security_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "data_security_intent": {
        "keywords": ["data security", "how is my data protected", "data security", "data protection", "is my data safe"],
        "response": [
            "We protect your data using several measures. All recordings are encrypted, and access to your information is strictly limited to authorised personnel. We also log and audit all access to ensure your data is secure.",
            "Data security is a priority. We use encryption and strict access controls. Only authorised personnel can access your data for specific reasons, and we keep a detailed log of every access."
        ],
        "follow_up": "Would you like to know more about how we handle third-party access?",
        "follow_up_responses": {
            "yes": "third_party_sharing_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "send_summary_to_email_intent": {
        "keywords": ["send to email", "send to my email", "send summary", "email me the summary", "listen later"],
        "response": "Okay, I've sent the summary to your email address. You should see it in your inbox shortly."
    },
    
    "application_access_intent": {
        "keywords": ["which applications do you have access to", "what apps can you see", "app access", "which apps are connected", "which applications do you have access to on my device"],
        "response": [
            "Currently, I have limited access to your calendar and your reminders application. This allows me to help you schedule events and create lists with voice commands. Would you like to review or change these settings?",
            "I'm integrated with your phone's calendar and reminders apps to provide features like setting up appointments and creating to-do lists. I do not have access to your private messages or photos. You can manage my access to these apps at any time. Would you like me to guide you on how to do that?"
        ],
        "follow_up": "You can say 'manage my app access' or 'no'.",
        "follow_up_responses": {
            "manage": "manage_app_access_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "manage_app_access_intent": {
        "keywords": ["manage my app access", "change my settings"],
        "response": [
            "Okay, to manage my app access, you can either say the name of the app you want to disable, or I can walk you through the process. Which would you prefer?",
            "You can disable my access to your applications by saying, 'disable access to my calendar' or 'remove your connection to reminders'. What would you like to do?"
        ]
    },
    "request_permission_call_intent": {
        "keywords": ["Please call", "Make a call", "Please make a call", "I would like to call", "Please call my friend John Doe"],
        "response": [
            "I'd love to help you with that, but I need access to your contacts and phone application to make calls. If you grant me access, I can make calls for you with just your voice. Would you like to grant me permission now?",
            "I can't make that call for you yet because I don't have access to your contacts. By giving me access, I can connect you to anyone in your contacts by simply using your voice. Would you like me to enable this feature for you?"
        ],
        
        "follow_up_responses": {
            "yes": "permission_granted_call_intent",
            "no": "Okay, I won't enable that feature. What else can I help you with?"
        }
    },
    "permission_granted_call_intent": {
        "keywords": ["yes", "grant access", "enable"],
        "response": [
            "Great! Permission to access your contacts and phone has been granted. I can now make call for you. ",
        ]
    },
    "what_data_is_collected_intent": {
        "keywords": ["what data do you collect", "what information do you gather", "what information is collected", "data gathering"],
        "response": [
            "I collect your voice recordings and their transcripts to help me understand your commands. I may also collect personal information like your name or email if you provide it. We only ever process sensitive information like racial origins or religious beliefs with your explicit consent. Would you like to know more about how this data is used?",
            "My primary function is to process your voice recordings and transcripts. This data helps me provide services and improve my responses. Your personal information, such as your name, is only collected if you choose to share it. You can always ask me what data I have on you."
        ],
        "follow_up": "You can say 'yes, tell me more' or 'no thanks'.",
        "follow_up_responses": {
            "yes": "how_data_is_used_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "how_data_is_used_intent": {
        "keywords": ["how is my data used", "what do you do with my data", "yes, tell me more", "yes"],
        "response": [
            "I use your data to improve my voice recognition and give you more accurate, personalised responses. For example, if you often ask me to create shopping lists, I learn from that to understand future requests better. I also use it for security, to prevent fraud, and for legal compliance. Does that help clarify things?",
            "Your data is used to provide and improve my services. It helps me personalise my interactions with you and communicate effectively. It's also used for essential functions like security and fraud prevention. Essentially, your data helps me help you better."
        ],
        "follow_up": "You can say 'yes' or 'I have another question'.",
        "follow_up_responses": {
            "yes": "clarification_confirmed_intent",
            "another question": "fallback_intent"
        }
    },
    "clarification_confirmed_intent": {
        "keywords": ["yes", "sounds good", "i get it now"],
        "response": [
            "Great! I'm glad I could help. What else can I assist you with regarding your privacy?",
            "Wonderful. Is there anything else you'd like to know about your data or privacy settings?"
        ]
    },
    "third_party_sharing_intent": {
        "keywords": ["do you share my data", "who sees my data", "third party data"],
        "response": [
            "I do not collect any information from third parties. Your data is also not sold to anyone. We only share information in very specific situations to provide our services, and only with your explicit consent. Would you like to know more about these specific situations?",
            "We never collect information from outside sources. Any data sharing with a third party only happens with your explicit consent and for the purpose of providing a specific service. Your privacy is a top priority."
        ],
        "follow_up": "You can say 'tell me more' or 'no thanks'.",
        "follow_up_responses": {
            "tell me more": "explain_data_sharing_details_intent",
            "no thanks": "Okay, what else can I help you with?"
        }
    },
    "explain_data_sharing_details_intent": {
        "keywords": ["tell me more", "what are those situations"],
        "response": [
            "To provide our services, we might need to share data with a secure payment processor if you make a purchase through me. For a more detailed breakdown, you can visit the full privacy policy online.",
            "Our policy is to only share information to fulfill a specific request you've made, and only when necessary. We always aim to get your consent first. You can always check the privacy policy for a comprehensive list of these instances."
        ]
    },
   # "data_security_intent": {
        #"keywords": ["how is my data protected", "data security"],
       # "response": [
           # "Data security is a top priority. All of your voice recordings and transcripts are encrypted both while they are being sent to us and while they are stored on our servers. Think of it like your data is locked in a secure vault. Only authorised personnel can access it, and every access is logged.",
           # "We protect your data with several technical measures. We use industry-standard encryption, which is like scrambling your data to keep it private. Access is strictly controlled, and we keep a detailed audit log to monitor who has accessed it and why. While no system is 100% secure, we take every step to protect your information."
        #],
        #"follow_up": "Would you like to know more about data retention?",
        #"follow_up_responses": {
            #"yes": "set_data_retention_intent",
            #"no": "Okay, what else can I help you with?"
        #}
    #},
    "user_rights_intent": {
        "keywords": ["what are my rights", "how can i manage my data", "am i in control of my data"],
        "response": [
            "You have full control over your data. You can delete your recordings whenever you wish. If you'd like to exercise other privacy rights, like getting a copy of your data, I can send a link to the data request form to your phone now. Would you like me to do that?",
            "Your data belongs to you. You can manage and delete your recordings at any time. For more complex requests, like accessing all your data or opting out of certain services, I can send you a link to our privacy portal. Shall I send that link now?"
        ],
        "follow_up": "You can say 'yes, send the link' or 'no thanks'.",
        "follow_up_responses": {
            "yes": "send_link_intent",
            "no": "Okay, what else can I help you with?"
        }
    },
    "send_link_intent": {
        "keywords": ["yes, send the link", "send it", "please do"],
        "response": [
            "A link to the data request form has been sent to your phone. Let me know if you need anything else.",
            "Link sent! Please check your email or messages. I’m here if you have any more questions."
        ]
    },
    "mute_mic_intent": {
        "keywords": ["mute microphone", "privacy mode", "turn off mic", "mute you"],
        "response": [
            "Microphone muted. I will not be able to hear you until you unmute me. You can say 'unmute' to turn the microphone back on.",
            "I'm now in privacy mode. The microphone is disabled and I will not respond to any commands. Just say 'unmute' when you're ready to talk again."
        ],
    },
    "unmute_mic_intent": {
        "keywords": ["unmute", "turn on microphone", "wake up"],
        "response": [
            "Microphone unmuted. I'm ready to listen.",
            "Okay, I'm back. What can I do for you?"
        ],
    },
    "fallback_intent": {
        "keywords": [],
        "response": [
            "I'm sorry, I didn't quite catch that. I can help you with questions about your privacy, data usage, and recordings. What would you like to know?",
            "I didn't understand. Could you please rephrase that?"
        ],
    },
    "exit_intent": {
        "keywords": ["stop", "exit", "goodbye", "Thank you"],
        "response": [
            "Goodbye! Feel free to ask me anything about your privacy whenever you're ready.",
            "Okay, shutting down. Have a great day!"
        ],
    } 
}
  