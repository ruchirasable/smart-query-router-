from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Dummy example: Only "smart" queries go to a paid API (like OpenAI)
def is_smart_query(query):
    # simple logic — real version could use keyword analysis or ML
    keywords = ["analyze", "summarize", "generate", "predict"]
    return any(word in query.lower() for word in keywords)

@app.route('/query', methods=['POST'])
def handle_query():
    data = request.get_json()
    query = data.get("query", "")

    if is_smart_query(query):
        # send to "paid AI API" (mocked for now)
        response = {"source": "paid_api", "answer": f"AI-generated answer for: {query}"}
    else:
        # process locally (via Python logic)
        response = {"source": "local_python", "answer": f"Simple logic processed: {query}"}

    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)

