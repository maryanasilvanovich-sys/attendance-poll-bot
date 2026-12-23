import os
import json
import urllib.request

token = os.environ["BOT_TOKEN"]

url = f"https://api.telegram.org/bot{token}/getUpdates"

with urllib.request.urlopen(url) as response:
    data = json.loads(response.read())

for update in data.get("result", []):
    message = update.get("message", {})
    chat = message.get("chat", {})
    if chat.get("type") in ("group", "supergroup"):
        print("GROUP ID:", chat["id"])
        print("GROUP TITLE:", chat.get("title"))
