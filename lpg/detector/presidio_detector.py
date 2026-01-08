from presidio_analyzer import AnalyzerEngine
from detector.base import DetectionResult

class PresidioDetector:
    def __init__(self):
        self.engine = AnalyzerEngine()

    def detect(self, text: str):
        results = self.engine.analyze(
            text=text,
            language="en",
            entities=[
                "PERSON",
                "EMAIL_ADDRESS",
                "PHONE_NUMBER",
                "CREDIT_CARD",
                "LOCATION"
            ]
        )

        detections = []
        for r in results:
            detections.append(
                DetectionResult(
                    entity_type=f"pii.{r.entity_type.lower()}",
                    start=r.start,
                    end=r.end,
                    text=text[r.start:r.end]
                )
            )
        return detections
