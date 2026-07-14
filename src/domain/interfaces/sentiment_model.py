from abc import ABC, abstractmethod

class ISentimentClassifier(ABC):
    @abstractmethod
    def predict(self, text: str) -> str:
        pass