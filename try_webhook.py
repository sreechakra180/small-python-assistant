"""Test the Messenger webhook on this computer. Nothing is sent to Facebook."""
import os

os.environ.update(ACCESS_TOKEN="test", VERIFY_TOKEN="my-check-word")
import jarvis

sent = []
jarvis.requests.post = lambda url, params=None, json=None: sent.append(json)
client = jarvis.app.test_client()

print("Correct check word:", client.get("/webhook/?hub.verify_token=my-check-word&hub.challenge=4711").text)
print("Wrong check word:  ", client.get("/webhook/?hub.verify_token=guess&hub.challenge=4711").text)
for text in ("hello", "12 * (3 + 4)", "10 / 0"):
    event = {"entry": [{"messaging": [{"sender": {"id": "42"}, "message": {"text": text}}]}]}
    code = client.post("/webhook/", json=event).status_code
    print(f"Message {text!r} -> status {code}, reply: {sent[-1]['message']['text']}")
