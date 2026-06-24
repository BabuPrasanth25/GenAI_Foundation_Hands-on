import requests
import json
import os
from dotenv import load_dotenv

# ─── Load environment variables from .env file ────────────────────────────────
load_dotenv(override=True)  # override=True allows .env values to overwrite existing env vars

# ─── Configuration ──────────────p──────────────────────────────────────────────
API_KEY = os.getenv("ANTHROPIC_API_KEY")


ENDPOINT = "https://llmgw-wp.tekstac.com/v1/chat/completions"

# ─── Headers (same as Postman Headers tab) ────────────────────────────────────
headers = {
    "x-api-key": API_KEY,
    "anthropic-version": "2023-06-01",
    "content-type": "application/json"
}

# ─── Request Body (same as Postman Body → raw → JSON) ─────────────────────────
payload = {
    "model": "global.anthropic.claude-haiku-4-5-20251001-v1:0",
    "max_tokens": 256,
    "temperature": 0.5,
    "system": "You are a helpful assistant.",
    "messages": [
        {
            "role": "user",
            "content": "What is the capital of india?"
        }
    ]
}

# ─── Send POST Request ─────────────────────────────────────────────────────────
response = requests.post(ENDPOINT, headers=headers, json=payload)

# ─── Display Response ──────────────────────────────────────────────────────────
print(f"Status Code : {response.status_code}")
print(f"Response    :\n{json.dumps(response.json(), indent=2)}")

# ─── Extract just the assistant's reply ───────────────────────────────────────
try:
    if response.status_code == 200:
        data = response.json()

        # Correct parsing for your API response
        reply = data["choices"][0]["message"]["content"]

        print(f"\n Assistant says:\n{reply}")

    else:
        print(f"Request failed with status code: {response.status_code}")
        print(f"Error: {response.text}")

except Exception as e:
    print(f"Failed to parse JSON response.")
    print(f"Raw response:\n{response.text}")
