
print("=" * 50)
print("🤖 Welcome to RuleBot!")
print("Type 'bye' or 'exit' anytime to quit.")
print("=" * 50)

responses = {
    "hello": "Hello! 👋",
    "hi": "Hi there! 😊",
    "good morning": "Good Morning! 🌞",
    "good afternoon": "Good Afternoon! ☀️",
    "good evening": "Good Evening! 🌙",

    "how are you": "I'm doing great! Thanks for asking. 😊",
    "what is your name": "I'm RuleBot, your AI chatbot.",
    "who created you": "I was created using Python and if-else logic.",
    "help": "You can greet me, ask my name, ask how I am, or type 'bye' to exit.",
    "thanks": "You're welcome! 😄",
    "thank you": "Happy to help! 😊",

    "what is ai": "AI stands for Artificial Intelligence.",
    "python": "Python is a popular programming language used for AI.",
    "weather": "Sorry, I can't check live weather yet.",
    "time": "Sorry, I can't tell the current time yet.",
    "date": "Sorry, I can't tell today's date yet.",

    "who are you": "I'm a simple Rule-Based AI Chatbot.",
    "what can you do": "I can answer predefined questions and chat with you.",
    "bye": "Goodbye! Have a wonderful day! 👋",
    "exit": "Goodbye! Have a wonderful day! 👋"
}

while True:

    user = input("\nYou: ").strip().lower()

    if user in ["bye", "exit"]:
        print("Bot:", responses[user])
        break

    elif user in responses:
        print("Bot:", responses[user])

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Try saying 'hello', 'help', or 'how are you'.")