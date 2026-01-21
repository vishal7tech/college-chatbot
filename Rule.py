# Yeh comment hai – computer isko ignore karta hai, hum log padhte hain

# Yeh hamara "dimaag" hai – sawaal aur jawab ka phonebook jaisa
responses = {
    "what are the college fees?": "College ke fees 1,02,000 rupaye per year hain.",
    "when is the admission deadline?": "Admission last date 30 June hai.",
    "how do i apply?": "Website pe jaao aur online form bhar do.",
    "hello": "Arre hello! Kaise ho bhai?",
    "kya haal hai": "Mast hu bhai, tu bata?",
}

# Yeh function hai jo sawaal ka jawab dhoondta hai
def get_response(user_input):
    user_input = user_input.lower()          # sabko chhote letters mein badal do
    if user_input in responses:
        return responses[user_input]
    else:
        return "Sorry bhai, yeh sawaal samajh nahi aaya. Kuch aur pooch na!"

# Yeh welcome message aur loop tabhi chalega jab file direct run ho
if __name__ == '__main__':
    print("Hello! Main tera college wala chatbot hu.")
    print("Sawaal pooch, ya 'quit' likh ke nikal ja sakta hai.")

    # Yeh loop hai – baar-baar baat karne ke liye
    while True:
        user_input = input("You: ")           # tu jo likhega woh yahan aayega
        if user_input.lower() == "quit":
            print("Bot: Chal fir milte hain! Bye 👋")
            break                             # loop band kar do
        response = get_response(user_input)
        print("Bot: " + response)