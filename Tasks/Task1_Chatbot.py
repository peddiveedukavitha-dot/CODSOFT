def chatbot():
    print("Welcome to Simple Chatbot!")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hi there! How can I help you?")
        elif user == "how are you":
            print("Bot: I am fine! Thank you for asking.")
        elif user == "what is your name":
            print("Bot: I am a simple rule-based chatbot.")
        elif user == "bye":
            print("Bot: Goodbye! Have a great day!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
