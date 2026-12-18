import os

import requests
from dotenv import load_dotenv

load_dotenv()

def send_telegram_message(chat_id: str, text: str) -> None:
 token = os.getenv("TELEGRAM_BOT_TOKEN")
 url = f"https://api.telegram.org/bot{token}/sendMessage"
 payload = {
 "chat_id": chat_id,
 "text": text,
 }
 requests.post(url, data=payload, timeout=10)