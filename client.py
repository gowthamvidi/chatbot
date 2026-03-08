
import requests

print("Terminal Chat Client (type quit to exit)")

while True:
user_input = input("You: ")

if user_input.lower() == "quit":
break

r = requests.get(
"http://127.0.0.1:8000/chat/",
params={"message": user_input}
)

print("Bot:", r.json()["response"])
