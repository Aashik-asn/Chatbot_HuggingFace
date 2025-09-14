from flask import Flask, request, jsonify
from transformers import pipeline
from flask_cors import CORS

# Setup Flask app
app = Flask(__name__)
CORS(app)

# Load Hugging Face Q&A pipeline
qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

with open("tnpl-text.txt","r", encoding="utf-8") as f:
    context=f.read()
# TNPL knowledge base (can be expanded later or loaded from file)


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")

    if not question:
        return jsonify({"error": "No question provided"}), 400

    # Run Q&A
    result = qa_pipeline(question=question, context=context)

    return jsonify({
        "question": question,
        "answer": result["answer"]
    })

if __name__ == "__main__":
    app.run(debug=True)
