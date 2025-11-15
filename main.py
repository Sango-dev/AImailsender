import json
from dotenv import load_dotenv
from openai_utils import generate_email_text
from email_utils import send_email

load_dotenv()

with open("users.json", "r") as f:
    users = json.load(f)

for user in users:
    email_text = generate_email_text(user)
    if email_text:
        send_email(user["email"], f"Hello {user['name']}!", email_text)
    else:
        print(f"⚠ Lost email for {user['name']} because of the error of generation")