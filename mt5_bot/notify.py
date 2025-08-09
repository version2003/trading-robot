import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw/sendMessage"
    payload = {"chat_id": 710420486, "text": message}
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"❌ Telegram error: {e}")
