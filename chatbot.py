def chatbot():
    print("🤖 Chatbot: Hello! I am your simple chatbot.")
    print("You can talk to me. Type 'bye' anytime to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("🤖 Chatbot: Hi there! Nice to meet you.")
        
        elif user_input == "how are you":
            print("🤖 Chatbot: I'm fine, thanks for asking! How about you?")
        
        elif user_input == "i am fine":
            print("🤖 Chatbot: That's great to hear!")
        
        elif user_input == "what is your name":
            print("🤖 Chatbot: My name is SimpleBot.")
        
        elif user_input == "who made you":
            print("🤖 Chatbot: I was created by a Python programmer.")
        
        elif user_input == "what can you do":
            print("🤖 Chatbot: I can chat with you and answer simple questions.")
        
        elif user_input == "tell me a joke":
            print("🤖 Chatbot: Why did the computer go to the doctor? Because it caught a virus!")
        
        elif user_input == "what is python":
            print("🤖 Chatbot: Python is a programming language used for coding.")
        
        elif user_input == "thank you":
            print("🤖 Chatbot: You're welcome!")
        
        elif user_input == "bye":
            print("🤖 Chatbot: Goodbye! Have a nice day.")
            break
        
        else:
            print("🤖 Chatbot: Sorry, I don't understand that. Try asking something else.")

# Start chatbot
chatbot()