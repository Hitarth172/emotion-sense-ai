from groq import Groq
from dotenv import load_dotenv

import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_emotion_report(history):

    if not history:
        return "No emotional history available."

    history_text = ""

    for item in history:

        history_text += (
            f"Emotion: {item.emotion}, "
            f"Sentiment: {item.sentiment}\n"
        )

    prompt = f"""
You are an emotional wellbeing analyst.

Below is a user's emotional history.

{history_text}

Generate:

1. Overall emotional trend
2. Most common emotion
3. Short recommendation

Keep response under 100 words.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content