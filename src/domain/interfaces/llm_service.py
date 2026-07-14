from abc import ABC, abstractmethod

class ILLMProvider(ABC):
    @abstractmethod
    def generate_action_plan(self, negative_feedbacks: list[str]) -> str:
        pass