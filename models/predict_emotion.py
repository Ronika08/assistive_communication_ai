from transformers import pipeline

# Load emotion detection model (local, no API key)
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)

def predict_emotion(text):
    """
    Predict emotion from user input text using deep learning
    """
    results = emotion_classifier(text)[0]

    # Get emotion with highest score
    emotion = max(results, key=lambda x: x["score"])

    return emotion["label"]


# Test the model
if __name__ == "__main__":
    test_input = "I am scared and my heart is beating fast"
    print("Input:", test_input)
    print("Predicted Emotion:", predict_emotion(test_input))
