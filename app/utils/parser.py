import json


def clean_json_response(content: str):

    try:
        return json.loads(content)

    except Exception:

        return {
            "emotion": "Unknown",
            "sentiment": "Neutral",
            "confidence": 0,
            "explanation": content
        }