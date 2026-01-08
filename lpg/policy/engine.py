import yaml

class PolicyEngine:
    def __init__(self, path: str):
        with open(path, "r") as f:
            self.policy = yaml.safe_load(f)

    def get_action(self, entity_type: str):
        return self.policy.get("rules", {}).get(entity_type, {}).get(
            "action",
            self.policy.get("default_action", "allow")
        )
