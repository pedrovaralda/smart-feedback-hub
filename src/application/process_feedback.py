from src.domain.entities.feedback import FeedbackItem
from src.domain.services.anonymizer import PIIAnonymizerService
from src.domain.interfaces.sentiment_model import ISentimentClassifier
from src.domain.interfaces.llm_service import ILLMProvider

class ProcessFeedbackUseCase:
    def __init__(self, sentiment_classifier: ISentimentClassifier, llm_provider: ILLMProvider):
        self.sentiment_classifier = sentiment_classifier
        self.llm_provider = llm_provider

    def execute(self, raw_feedbacks: list[str]) -> dict:
        processed_items: list[FeedbackItem] = []
        negative_list: list[str] = []

        for text in raw_feedbacks:

            clean_text = PIIAnonymizerService.anonymize(text)
            
            sentiment = self.sentiment_classifier.predict(clean_text)
            
            item = FeedbackItem(
                raw_content=text,
                anonymized_content=clean_text,
                sentiment=sentiment
            )
            processed_items.append(item)

            if sentiment == "Negativo":
                negative_list.append(clean_text)

        action_plan = self.llm_provider.generate_action_plan(negative_list)

        return {
            "items": processed_items,
            "action_plan": action_plan
        }