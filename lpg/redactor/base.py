from redactor.token_store import TokenStore

class Redactor:
    def __init__(self):
        self.tokens = TokenStore()

    def apply(self, text: str, detections, policy_engine):
        sanitized = text

        for d in detections:
            action = policy_engine.get_action(d.entity_type)

            if action == "mask":
                sanitized = sanitized.replace(d.text, "***")

            elif action == "tokenize":
                token = self.tokens.tokenize(d.text)
                sanitized = sanitized.replace(d.text, token)

            elif action == "block":
                raise ValueError(f"Blocked entity: {d.entity_type}")

        return sanitized
