from flask import Flask, render_template, request, jsonify
from nlp_engine import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot("faqs.json")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    result = bot.get_response(user_message)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
