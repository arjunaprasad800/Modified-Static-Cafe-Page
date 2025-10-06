from flask import Flask, request, jsonify, render_template
import nltk
from nltk import word_tokenize
import spacy
app = Flask(__name__)
nltk.download('punkt')

dep_parser = app("parser", config={"use_gpu": True})

def chat_container(response,dep_parser):
    response= fetch_response(dep_parser)
    return {"response": dep_parser(response)}
    def chat_box(user_input):
        user_input="Type your message..."
        
        if user_input == response:
            return jsonify({"response": "Hello! How can I assist you today?"})
        elif user_input != response:
            return jsonify({"response": "Error! Please try again."})
        elif user_input == " ":
            return jsonify({"response": "Waiting for your input..."})
        elif user_input == '/':
            return jsonify({"response": "You can ask me anything about your order status."})

@app.route('/')
def render_template():
    return render_template('chat.html',addeventlistner=setTimeout(100))
@app.route('/', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    response = chat_box(method=user_input)
    return jsonify(dep_parser(response))


if __name__ == '__main__':
    app.run(debug=True)