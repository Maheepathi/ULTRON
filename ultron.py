
from datetime import datetime

APP_NAME = "ULTRON"


def ultron(message):
    text = message.lower().strip()

    if text in ["hello", "hi", "hey"]:
        return "Hello! ULTRON is online. How can I help you?"

    elif "your name" in text or "who are you" in text:
        return "I am ULTRON, your personal AI assistant."

    elif "time" in text:
        current_time = datetime.now().strftime("%I:%M %p")
        return "Current time: " + current_time

    elif "date" in text:
        current_date = datetime.now().strftime("%d-%m-%Y")
        return "Today's date: " + current_date

    elif "your creator" in text or "who created you" in text:
        return "You are building me, one step at a time."

    elif "your purpose" in text:
        return "My purpose is to assist you with your tasks."

    elif "help" in text:
        return "I can respond to basic commands. More features are coming!"

    else:
        return "I don't know how to answer that yet. I am still learning."


print("=" * 40)
print("       ULTRON PERSONAL AI")
print("=" * 40)
print("ULTRON is online! Type 'exit' to stop.\n")


while True:
    user_input = input("You: ")

    if user_input.lower().strip() == "exit":
        print("ULTRON: Goodbye!")
        break

    response = ultron(user_input)
    print("ULTRON:", response)
