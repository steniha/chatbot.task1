print("=" * 10)
print("      WELCOME TO AI CHATBOT")
print("=" * 10)
print("Type 'bye' to exit the chatbot.\n")

while True:

    user = input("You: ").lower()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine and ready to help you.")

    elif user == "what is your name":
        print("Bot: My name is Rule-Based Chatbot.")

    elif user == "who created you":
        print("Bot: I was created using Python programming.")

    elif user == "help":
        print("Bot: I can answer simple questions.")
        print("Bot: Try asking:")
        print("     - Hello")
        print("     - How are you")
        print("     - What is your name")
        print("     - Time")
        print("     - Date")
        print("     - Thank you")

    elif user == "time":
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time is", current_time)

    elif user == "date":
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date is", current_date)

    elif user == "python":
        print("Bot: Python is a popular programming language.")

    elif user == "machine learning":
        print("Bot: Machine Learning enables computers to learn from data.")

    elif user == "artificial intelligence":
        print("Bot: Artificial Intelligence helps machines perform human-like tasks.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user in ["bye", "exit", "quit"]:
        print("Bot: Thank you for chatting with me. Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see available commands.")
