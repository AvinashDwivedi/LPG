from policy.engine import PolicyEngine
from redactor.base import Redactor
from detector.base import CompositeDetector
from audit.logger import AuditLogger

class LPGGateway:
    def __init__(self, policy_path: str):
        self.policy = PolicyEngine(policy_path)
        self.detector = CompositeDetector()
        self.redactor = Redactor()
        self.audit = AuditLogger()

    def sanitize(self, text: str):
        detections = self.detector.detect(text)
        sanitized = self.redactor.apply(text, detections, self.policy)
        self.audit.log(text, detections, self.policy)
        return sanitized
