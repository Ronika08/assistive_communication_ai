def generate_sentence(intent, emotion, original_text):
    """
    Generate a meaningful sentence based on intent and emotion
    """

    # Intent-based explanation
    intent_phrases = {
        "health_issue": "I am experiencing some physical discomfort",
        "sleep_problem": "I have been having trouble sleeping",
        "anxiety": "I am feeling very anxious",
        "fear": "I am feeling scared"
    }

    # Emotion-based feeling
    emotion_phrases = {
        "fear": "scared",
        "sadness": "sad",
        "anger": "angry",
        "joy": "happy",
        "neutral": "not feeling well",
        "anxiety": "anxious"
    }

    intent_part = intent_phrases.get(intent, "I am not feeling well")
    emotion_part = emotion_phrases.get(emotion, emotion)

    # Final sentence
    sentence = f"I am feeling {emotion_part} because {intent_part.lower()}."

    return sentence


# Test the generator
if __name__ == "__main__":
    print(generate_sentence("health_issue", "fear", "head pain scared"))
