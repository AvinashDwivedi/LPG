"""
Example usage of LPG (LLM Privacy Gateway) as a local library.

This file is NOT a server.
It demonstrates how LPG can be integrated into any Python application
before sending data to an LLM.
"""

from gateway import LPGGateway
from gateway.llm_proxy import forward_to_llm

def main():
    # Initialize LPG with a policy file
    gateway = LPGGateway(policy_path="policies/default.yaml")

    # Example prompt with sensitive data
    messages = [
        {
            "role": "user",
            "content": "My name is Avinash Kumar, email avinash@gmail.com and my API key is sk-1234567890abcdef"
        }
    ]

    # Sanitize messages before sending to LLM
    for msg in messages:
        msg["content"] = gateway.sanitize(msg["content"])

    # Prepare OpenAI-compatible payload
    payload = {
        "model": "gpt-4o",
        "messages": messages,
        "temperature": 0.7
    }

    print("Sanitized Payload:")
    print(payload)
    # Forward safely to LLM
    # response = forward_to_llm(payload)

    # print("LLM Response:")
    # print(response)


if __name__ == "__main__":
    main()
