import requests

API_URL = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
MODEL_ID = "emotion_aggregated-workflow_lang_en_stock"

def emotion_detector(text_to_analyze):
    """Return five emotion scores and dominant_emotion; None for blank input."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return None
    headers = {
        "grpc-metadata-mm-model-id": MODEL_ID,
        "Content-Type": "application/json",
    }
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    data = response.json()
    emotions = data["emotionPredictions"][0]["emotion"]
    names = ("anger", "disgust", "fear", "joy", "sadness")
    result = {name: float(emotions[name]) for name in names}
    result["dominant_emotion"] = max(names, key=lambda name: result[name])
    return result
