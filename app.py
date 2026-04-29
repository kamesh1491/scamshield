from flask import Flask, render_template, request
import os

app = Flask(__name__)

SCAM_KEYWORDS = [
    "lottery", "won", "prize", "click here",
    "urgent", "bank", "password", "otp",
    "free money", "claim now", "suspended",
    "verify account", "update kyc", "limited time",
    "congratulations", "gift card", "bitcoin"
]

def analyze_message(text):
    text = text.lower()
    score = 0
    found_words = []

    for word in SCAM_KEYWORDS:
        if word in text:
            score += 1
            found_words.append(word)

    if score >= 2:
        result = "HIGH RISK SCAM ⚠️"
        level = "high"
    elif score == 1:
        result = "SUSPICIOUS MESSAGE ⚠️"
        level = "medium"
    else:
        result = "SAFE MESSAGE ✅"
        level = "safe"

    return result, found_words, level


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    words = []
    level = ""

    if request.method == "POST":
        message = request.form["message"]
        result, words, level = analyze_message(message)

    return render_template("index.html",
                           result=result,
                           words=words,
                           level=level)


# 🔥 IMPORTANT: This part is for cloud deployment (Render)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
