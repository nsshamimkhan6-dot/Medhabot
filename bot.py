import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

def send(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}
    if keyboard:
        data["reply_markup"] = {
            "keyboard": keyboard,
            "resize_keyboard": True
        }
    requests.post(f"{API}/sendMessage", json=data)

@app.route("/")
def home():
    return "MedhaBot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.json

    if "message" in update:
        msg = update["message"]
        chat_id = msg["chat"]["id"]
        text = msg.get("text", "")

        if text == "/start":
            send(
                chat_id,
                "Welcome to MedhaBot! 🤖",
                [
                    [{"text": "👤 Profile"},
                     {"text": "📊 Status"}],
                    [{"text": "🎧 Support"}]
                ]
            )

        elif text == "👤 Profile":
            send(chat_id, "Your profile is active.")

        elif text == "📊 Status":
            send(chat_id, "Bot is online.")

        elif text == "🎧 Support":
            send(chat_id, "Please contact support.")

    return {"ok": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000)))
