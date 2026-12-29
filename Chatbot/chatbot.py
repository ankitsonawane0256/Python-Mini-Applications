import random


responses = {
    "hello": [
        "Hello! How are you?",
        "Hi! Nice to meet you.",
        "Hello! How can I help you?"
    ],

    "how are you": [
        "I'm doing great!",
        "I'm fine, thank you!",
        "I'm ready to chat with you!"
    ],

    "name": [
        "My name is PyBot.",
        "You can call me PyBot."
    ],

    "help": [
        "I can chat with you and answer simple questions.",
        "Try saying hello, asking my name, or asking the time."
    ],

    "bye": [
        "Goodbye!",
        "See you later!",
        "Have a nice day!"
    ]
}


def chatbot():
    print("===== PYBOT AI CHATBOT =====")
    print("Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").lower()

        if "hello" in user or "hi" in user:
            print("Bot:", random.choice(responses["hello"]))

        elif "how are you" in user:
            print("Bot:", random.choice(responses["how are you"]))

        elif "your name" in user or "who are you" in user:
            print("Bot:", random.choice(responses["name"]))

        elif "help" in user:
            print("Bot:", random.choice(responses["help"]))

        elif "bye" in user:
            print("Bot:", random.choice(responses["bye"]))
            break

        else:
            print("Bot: Sorry, I don't understand that.")


chatbot()