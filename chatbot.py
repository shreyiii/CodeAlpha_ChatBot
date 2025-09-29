def get_response(user_input):
    user_input = user_input.lower()
    
    greetings = ["hello", "hi", "hey", "hell0"]
    if any(word in user_input for word in greetings):
        return "Hi! How can I help you today?"
    
    # how keywords
    how_are_you = ["how are you", "how's it going", "how do you do"]
    if any(phrase in user_input for phrase in how_are_you):
        return "I'm fine, thanks for asking!"
    
    # Farewell keywords
    farewells = ["bye", "goodbye", "see you", "exit"]
    if any(word in user_input for word in farewells):
        return "Goodbye! Have a great day!"

    return ("Sorry, I didn't understand that. "
            "You can try saying things like 'hello', 'how are you', or 'bye'.")

def chatbot():
    print("Chatbot: Hello! You can type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)
        if any(word in user_input.lower() for word in ["bye", "goodbye", "see you", "exit"]):
            break
        print()

chatbot()
