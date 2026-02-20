import os
import requests

# Only read API key from env
API_KEY = os.getenv("GROQ_API_KEY")

# Hardcoded stable model (no env dependency)
MODEL = "llama-3.1-8b-instant"

URL = "https://api.groq.com/openai/v1/chat/completions"


def ask_groq(messages):
    if not API_KEY:
        return "(Missing GROQ_API_KEY in .env)"

    try:
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": MODEL,
            "messages": messages,
            "temperature": 0.7
        }

        res = requests.post(URL, headers=headers, json=payload, timeout=30)

        if res.status_code != 200:
            # Show Groq error instead of crashing
            return f"(Groq Error {res.status_code}) → {res.text}"

        data = res.json()

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"(Groq connection failed: {str(e)})"