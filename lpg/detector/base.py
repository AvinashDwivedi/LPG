from detector.presidio_detector import PresidioDetector
from detector.regex_detector import RegexDetector

class CompositeDetector:
    def __init__(self):
        self.detectors = [
            PresidioDetector(),
            RegexDetector()
        ]

    def detect(self, text: str):
        detections = []
        for detector in self.detectors:
            detections.extend(detector.detect(text))
        return detections

class DetectionResult:
    def __init__(self, entity_type: str, start: int, end: int, text: str):
        self.entity_type = entity_type
        self.start = start
        self.end = end
        self.text = text
