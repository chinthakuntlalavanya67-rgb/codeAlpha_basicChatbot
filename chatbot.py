def chatbot():
    print("Chatbot: Hello! I am your rule-based assistant. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()

        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hi there! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm functioning perfectly! How about you?")
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a great day ahead.")
            break
        else:
            print("Chatbot: That's interesting! Tell me more or ask me something else.")

if __name__ == "__main__":
    chatbot()