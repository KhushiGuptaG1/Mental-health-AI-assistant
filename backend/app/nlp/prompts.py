from app.core.config import settings
import httpx
from typing import Optional


async def process_chat_message(message: str, user_id: int) -> str:
    if settings.OPENAI_API_KEY and not settings.STRICT_SAFETY:
        # Use OpenAI API for chat response
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {settings.OPENAI_API_KEY}"},
                    json={
                        "model": settings.OPENAI_MODEL,
                        "messages": [
                            {"role": "system", "content": "You are a mental health assistant. Provide empathetic, safe, and supportive responses."},
                            {"role": "user", "content": message}
                        ],
                        "max_tokens": 150
                    }
                )
                response.raise_for_status()
                return response.json()["choices"][0]["message"]["content"]
            except httpx.HTTPStatusError:
                return "Sorry, I couldn't process that. Please try again."
    else:
        # Fallback rule-based response
        sentiment_score = rule_based_sentiment(message)
        if sentiment_score > 0.7:
            return "It sounds like you're feeling positive! Want to share more?"
        elif sentiment_score < 0.3:
            return "I'm here for you. It seems like you're feeling down. Would you like to talk about it?"
        else:
            return "Thanks for sharing. How can I support you today?"