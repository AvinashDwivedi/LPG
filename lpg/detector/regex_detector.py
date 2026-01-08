import re
from detector.base import DetectionResult

API_KEY_REGEX = re.compile(r"sk-[A-Za-z0-9]{20,}")

class RegexDetector:
    def detect(self, text: str):
        detections = []
        for match in API_KEY_REGEX.finditer(text):
            detections.append(
                DetectionResult(
                    entity_type="secrets.api_key",
                    start=match.start(),
                    end=match.end(),
                    text=match.group()
                )
            )
        return detections
