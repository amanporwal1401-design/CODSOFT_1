from chatbot import get_response, normalize

def test_greeting():
    response = get_response("Hello")
    assert response in [
        "Hello! How can I help you?",
        "Hi! Nice to meet you.",
        "Hey! What can I do for you?"
    ]

def test_name():
    response = get_response("What is your name?")
    assert "rule-based chatbot" in response.lower()

def test_help():
    response = get_response("What can you do?")
    assert "simple questions" in response.lower()

def test_thanks():
    response = get_response("Thank you")
    assert response in ["You're welcome!", "No problem!", "Happy to help!"]

def test_unknown():
    response = get_response("Tell me about quantum physics")
    assert "don't understand" in response.lower()

def test_normalization():
    assert normalize("Hello!!!") == "hello"

def test_empty_input():
    response = get_response("")
    assert "type something" in response.lower()

if __name__ == "__main__":
    test_greeting()
    test_name()
    test_help()
    test_thanks()
    test_unknown()
    test_normalization()
    test_empty_input()
    print("All tests passed!")
