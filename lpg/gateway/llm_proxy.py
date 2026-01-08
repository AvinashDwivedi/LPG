import requests
import os

OPENAI_BASE = os.getenv("OPENAI_API_BASE", "https://api.openai.com")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

def forward_to_llm(payload: dict):
    headers = {
        "Authorization": f"Bearer {OPENAI_KEY}",
        "Content-Type": "application/json"
    }

    resp = requests.post(
        f"{OPENAI_BASE}/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30
    )

    return resp.json()
