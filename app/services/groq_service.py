from groq import Groq
from dotenv import load_dotenv
import os

from app.utils.prompts import EMOTION_ANALYSIS_PROMPT
from app.utils.parser import clean_json_response

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found in .env file"
    )

client = Groq(
    api_key=GROQ_API_KEY
)


def analyze_emotion(text: str):
    """
    Analyze user text and return:
    emotion
    sentiment
    confidence
    explanation
    """

    try:

        prompt = EMOTION_ANALYSIS_PROMPT.format(
            text=text
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            temperature=0.2,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = getattr(response.choices[0].message, "content", "") or ""
        result = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return clean_json_response(result)

    except Exception as e:

        return {
            "emotion": "Unknown",
            "sentiment": "Neutral",
            "confidence": 0,
            "explanation": f"Groq Error: {str(e)}"
        }