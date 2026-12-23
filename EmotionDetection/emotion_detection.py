"""Emotion detection using the Watson NLP service."""
import requests

URL = ("https://sn-watson-emotion.labs.skills.network/v1/"
       "watson.runtime.nlp.v1/NlpService/EmotionPredict")
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
TIMEOUT_SECONDS = 10
RESULT_KEYS = ("anger", "disgust", "fear", "joy", "sadness", "dominant_emotion")


def emotion_detector(text_to_analyse: str) -> dict:
    """Return emotion scores and the dominant emotion for the given text."""
    payload = {"raw_document": {"text": text_to_analyse}}
    response = requests.post(URL, json=payload, headers=HEADERS, timeout=TIMEOUT_SECONDS)
    if response.status_code == 400:
        return dict.fromkeys(RESULT_KEYS)
    response.raise_for_status()

    emotions = response.json()["emotionPredictions"][0]["emotion"]
    dominant_emotion = max(emotions, key=emotions.get)
    return {**emotions, "dominant_emotion": dominant_emotion}