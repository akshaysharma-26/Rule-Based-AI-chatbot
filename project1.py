print("🤖 Welcome to Rule-Based AI Chatbot!")
print("Type 'bye' or 'exit' to stop.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! Welcome to our chatbot.")

    elif user_input == "how are you":
        print("Bot: I am doing great! How can I help you?")

    elif user_input == "help":
        print("Bot: I can respond to greetings and simple questions.")

    elif user_input == "bye" or user_input == "exit":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")