import hashlib
import json
import time

class AuditLogger:
    def log(self, text: str, detections, policy_engine):
        for d in detections:
            action = policy_engine.get_action(d.entity_type)
            record = {
                "ts": time.time(),
                "hash": hashlib.sha256(text.encode()).hexdigest(),
                "entity": d.entity_type,
                "action": action
            }
            print(json.dumps(record))
