from flask import Flask, render_template, request, jsonify
from engine import NOVAEngine

app = Flask(__name__)
engine = NOVAEngine()

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    if not message:
        return jsonify({"reply": "Send me a message to begin."}), 400
    return jsonify({"reply": engine.respond(message)})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
