from src.domain.interfaces.sentiment_model import ISentimentClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

class SklearnSentimentClassifier(ISentimentClassifier):
    def __init__(self):
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('clf', LogisticRegression())
        ])
        self._mock_train()

    def _mock_train(self):
        X = ["ótimo produto excelente", "pessimo serviço horrível atrasou", "bom atendimento", "ruim sem qualidade"]
        y = ["Positivo", "Negativo", "Positivo", "Negativo"]
        self.pipeline.fit(X, y)

    def predict(self, text: str) -> str:
        return self.pipeline.predict([text])[0]