EMOTION_ANALYSIS_PROMPT = """
You are an emotion analysis expert.

Analyze the user's text and return ONLY valid JSON.

{{
    "emotion": "",
    "sentiment": "",
    "confidence": 0,
    "explanation": ""
}}

Rules:
- emotion should be one word
- sentiment should be Positive, Negative, or Neutral
- confidence should be between 0 and 100
- explanation should be short

Text:
{text}
"""