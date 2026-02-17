from transformers import pipeline
from app.core.config import settings


class SentimentAnalyzer:
    def __init__(self):
        self.analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    
    def analyze(self, text: str) -> float:
        result = self.analyzer(text)[0]
        score = result["score"] if result["label"] == "POSITIVE" else 1.0 - result["score"]
        return score


def rule_based_sentiment(text: str) -> float:
    positive_words = {"happy", "good", "great", "awesome", "positive"}
    negative_words = {"sad", "bad", "terrible", "awful", "negative"}
    
    text = text.lower()
    positive_count = sum(1 for word in text.split() if word in positive_words)
    negative_count = sum(1 for word in text.split() if word in negative_words)
    
    total = positive_count + negative_count
    if total == 0:
        return 0.5  # Neutral
    return positive_count / total


sentiment_analyzer = SentimentAnalyzer() if not settings.STRICT_SAFETY else None