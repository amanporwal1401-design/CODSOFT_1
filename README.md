# Rule-Based Chatbot

A simple chatbot that responds to user messages using predefined rules and pattern matching.

## Features

- Simple graphical chat interface using Tkinter
- Predefined if/else-style rules
- Pattern matching with regular expressions
- Greetings and basic conversation
- Answers questions about the chatbot
- Date and time responses
- Unknown-input fallback response
- Clear Chat button
- Automated tests
- No external Python packages required

## Requirements

- Python 3.x
- Tkinter (normally included with standard Python installations)

## How to run

Open a terminal in this folder and run:

```bash
python main.py
```

Then type messages into the input box.

Try:

```text
Hello
How are you?
What is your name?
What can you do?
What is the date?
What time is it?
Thank you
Bye
```

## How to test

Run:

```bash
python test_chatbot.py
```

Expected output:

```text
All tests passed!
```

## How it works

This chatbot does not use machine learning.

It follows predefined rules:

```text
User input
    ↓
Convert text to lowercase
    ↓
Remove unnecessary punctuation
    ↓
Check predefined patterns
    ↓
Matching rule found?
   /       \
 Yes        No
 ↓           ↓
Response    Fallback response
```

For example:

```text
User: Hello
      ↓
Pattern "hello" detected
      ↓
Bot: Hello! How can I help you?
```

## AI/NLP concept

This project introduces basic **Natural Language Processing (NLP)** concepts such as:

- Text normalization
- Keyword detection
- Pattern matching
- Intent-like rule detection
- Conversation flow

It is called rule-based because the responses are manually defined instead of learned from training data.

## Demo explanation

You can explain it like this:

> "This project is a rule-based chatbot. It takes the user's text, normalizes it, and checks the input against predefined patterns. If a matching pattern is found, the chatbot returns a predefined response. If no rule matches, it gives a fallback response. This demonstrates basic NLP and conversation flow without machine learning."

## Project structure

```text
rule_based_chatbot/
├── main.py
├── chatbot.py
├── test_chatbot.py
├── README.md
└── requirements.txt
```
