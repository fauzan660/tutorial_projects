from flask import Flask, request, jsonify
from flask_cors import CORS  # Import CORS
import pickle
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
from nltk.stem.porter import PorterStemmer

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

ps = PorterStemmer()
nltk.download('punkt')
nltk.download('stopwords')

# Preprocessing function
def preprocess_text(text):
    text = text.lower()
    text = word_tokenize(text)
    y = []
    for words in text:
        if words.isalnum():
            y.append(words)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(ps.stem(i))

    return " ".join(y)

# Spam classifier function
def spam_classifier(incoming_data):
    tfidf = pickle.load(open('files/vectorizer (1).pkl', 'rb'))
    model = pickle.load(open('files/model (1).pkl', 'rb'))

    transformed_sms = preprocess_text(incoming_data)
    vector_input = tfidf.transform([transformed_sms])
    result = model.predict(vector_input)[0]

    if result == 1:
        return "Spam"
    else:
        return "Not Spam"

# Route to handle incoming data
@app.route('/api/data', methods=['POST'])
def receive_data():
    try:
        data = request.json.get('data')
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        result = spam_classifier(data)
        response = {
            "message": "Data classified successfully!",
            "originalData": data,
            "Classified data": result
        }
        return jsonify(response), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
