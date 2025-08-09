import requests

# Replace with your token and chat ID
TOKEN = "7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw"
CHAT_ID = "710420486"

def send_telegram(message):
    url = f"https://api.telegram.org/bot7996830488:AAFvjnvd6TNW4VL7_IImI4c7KDh0agYP0aw/sendMessage"
    data = {
        "chat_id": 710420486,
        "text": message
    }
    response = requests.post(url, data=data)
    return response.status_code
