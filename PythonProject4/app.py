from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from ai_engine import process_command

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    message = data.get("message", "")
    if not message:
        return jsonify({"reply": "No input received."})

    reply = process_command(message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
