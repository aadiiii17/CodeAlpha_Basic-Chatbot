import random
from datetime import datetime
def greet():
    greetings = [
        "Hello! 😊",
        "Hi! Nice to meet you!",
        "Hey! How can I help you today?"
    ]
    return random.choice(greetings)


def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the computer go to the doctor? It caught a virus!",
        "Why was the Python developer calm? Because they had no exceptions!"
    ]
    return random.choice(jokes)


def motivate():
    quotes = [
        "Believe in yourself. You can do it!",
        "Success is the sum of small efforts repeated daily.",
        "Every expert was once a beginner.",
        "Keep learning, keep growing!"
    ]
    return random.choice(quotes)


def calculator(expression):
    try:
        result = eval(expression)
        return f"The answer is: {result}"
    except:
        return "Invalid calculation."


def chatbot():
    print("=" * 50)
    print("🤖 AI Rule-Based Chatbot")
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit.")
    print("=" * 50)

    while True:
        user = input("\nYou: ").strip().lower()

        # Greetings
        if user in ["hello", "hi", "hey", "good morning", "good evening"]:
            print("Bot:", greet())

        # Feelings
        elif user in ["how are you", "how are you?"]:
            print("Bot: I'm doing great! Thanks for asking. 😊")

        elif user in ["i am fine", "fine", "good"]:
            print("Bot: That's wonderful! 😄")

        elif user in ["bad", "not good", "sad"]:
            print("Bot: I'm sorry to hear that. Tomorrow will be better! ❤️")

        # Name
        elif "your name" in user:
            print("Bot: My name is PyBot.")

        # Time
        elif "time" in user:
            current_time = datetime.now().strftime("%I:%M:%S %p")
            print("Bot: Current time is", current_time)

        # Date
        elif "date" in user:
            current_date = datetime.now().strftime("%d-%m-%Y")
            print("Bot: Today's date is", current_date)

        # Joke
        elif "joke" in user:
            print("Bot:", tell_joke())

        # Motivation
        elif "motivate" in user or "motivation" in user:
            print("Bot:", motivate())

        # Calculator
        elif user.startswith("calculate"):
            expression = user.replace("calculate", "").strip()
            print("Bot:", calculator(expression))

        # Help
        elif user == "help":
            print("\nAvailable Commands")
            print("- hello / hi / hey")
            print("- how are you")
            print("- your name")
            print("- time")
            print("- date")
            print("- joke")
            print("- motivate")
            print("- calculate 25+10")
            print("- bye")

        # Exit
        elif user == "bye":
            print("Bot: Goodbye! Have a wonderful day! 👋")
            break

        # Unknown input
        else:
            print("Bot: Sorry, I don't understand that.")
            print("Type 'help' to see what I can do.")


# Run the chatbot
chatbot()