
import requests


def emotion_detector(text_to_analyze):

    if not text_to_analyze or not text_to_analyze.strip():
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id":
        "emotion_aggregated-workflow_lang_en_stock"
    }

    try:
        response = requests.post(
            url,
            json={"raw_document": {"text": text_to_analyze}},
            headers=headers
        )

        if response.status_code == 200:
            data = response.json()
            emotions = data["emotionPredictions"][0]["emotion"]

            dominant_emotion = max(emotions, key=emotions.get)

            return {
                "anger": emotions["anger"],
                "disgust": emotions["disgust"],
                "fear": emotions["fear"],
                "joy": emotions["joy"],
                "sadness": emotions["sadness"],
                "dominant_emotion": dominant_emotion
            }

        elif response.status_code == 400:
            return {
                "anger": None,
                "disgust": None,
                "fear": None,
                "joy": None,
                "sadness": None,
                "dominant_emotion": None
            }

        return None

    except requests.exceptions.RequestException:
        return None
