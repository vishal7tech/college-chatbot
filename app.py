from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__, static_folder='static', static_url_path='/static')

# Chatbot responses from your original Rule.py
responses = {
    "what are the college fees?": "College ke fees 1,02,000 rupaye per year hain.",
    "when is the admission deadline?": "Admission last date 30 June hai.",
    "how do i apply?": "Website pe jaao aur online form bhar do.",
    "hello": "Arre hello! Kaise ho bhai?",
    "kya haal hai": "Mast hu bhai, tu bata?",
}

def get_response(user_input):
    user_input = user_input.lower()
    if user_input in responses:
        return responses[user_input]
    else:
        return "Sorry bhai, yeh sawaal samajh nahi aaya. Kuch aur pooch na!"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    bot_response = get_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8080)
