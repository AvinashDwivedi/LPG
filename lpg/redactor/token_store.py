import uuid
import time

class TokenStore:
    def __init__(self):
        self.store = {}

    def tokenize(self, value: str):
        token = f"TOKEN_{uuid.uuid4().hex[:8]}"
        self.store[token] = {
            "value": value,
            "ts": time.time()
        }
        return token
