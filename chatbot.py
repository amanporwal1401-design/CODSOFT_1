import re
import random
from datetime import datetime

RULES = [
    (
        ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
        [
            "Hello! How can I help you?",
            "Hi! Nice to meet you.",
            "Hey! What can I do for you?"
        ]
    ),
    (
        ["how are you", "how are u"],
        [
            "I'm doing great! Thanks for asking.",
            "I'm fine and ready to help."
        ]
    ),
    (
        ["your name", "what is your name", "who are you"],
        [
            "I'm a simple rule-based chatbot.",
            "I'm a chatbot that responds using predefined rules."
        ]
    ),
    (
        ["help", "what can you do"],
        [
            "I can answer simple questions about greetings, my purpose, the date, time, and basic conversation."
        ]
    ),
    (
        ["thank you", "thanks", "thank"],
        [
            "You're welcome!",
            "No problem!",
            "Happy to help!"
        ]
    ),
    (
        ["bye", "goodbye", "see you"],
        [
            "Goodbye! Have a great day!",
            "See you later!"
        ]
    ),
]

def normalize(text):
    return re.sub(r"[^a-z0-9\s]", " ", text.lower()).strip()

def contains_phrase(text, phrase):
    pattern = r"(?<!\w)" + re.escape(phrase) + r"(?!\w)"
    return re.search(pattern, text) is not None

def get_response(user_input):
    text = normalize(user_input)

    if not text:
        return "Please type something so I can respond."

    # Dynamic rules
    if contains_phrase(text, "what is the date") or contains_phrase(text, "date today"):
        return "Today's date is " + datetime.now().strftime("%d %B %Y") + "."

    if contains_phrase(text, "what time is it") or contains_phrase(text, "current time"):
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    # Predefined rules
    for keywords, responses in RULES:
        if any(contains_phrase(text, keyword) for keyword in keywords):
            return random.choice(responses)

    return (
        "I'm sorry, I don't understand that yet. "
        "Try asking about my name, what I can do, the date, the time, or say hello."
    )
