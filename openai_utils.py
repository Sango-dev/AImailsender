import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_email_text(user):
    try:
        prompt = f"""
                Write a short, friendly email for {user['name']} from the city of {user['city']}.
                Mention their hobbies: {', '.join(user['hobbies'])}.
                Show genuine interest in their passions and smoothly recommend our calm, ADHD-friendly music that can help them relax and focus.
                Include an inspiring quote from a well-known great person.
                At the end of the email, add a warm signature that includes the name “Sango”.
                """
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role" : "user", "content" : prompt}]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ Error generation text for {user['name']}: {e}")
        return None
