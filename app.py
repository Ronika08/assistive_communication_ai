# app.py
# Full integration of NLP + ML + DL + Generative AI

from nlp.preprocess import preprocess_text
from models.predict_intent import predict_intent
from models.predict_emotion import predict_emotion
from models.generative_expander import generate_sentence_generative


def run_system(user_input):
    """
    Run the full assistive communication pipeline
    """

    # Step 1: NLP preprocessing
    clean_text = preprocess_text(user_input)

    # Step 2: Predict intent (ML)
    intent = predict_intent(clean_text)

    # Step 3: Predict emotion (Deep Learning)
    emotion = predict_emotion(user_input)

    # Step 4: Generate clear sentence (Generative AI)
    final_sentence = generate_sentence_generative(
        user_text=clean_text,
        intent=intent,
        emotion=emotion
    )

    return {
        "original_input": user_input,
        "clean_text": clean_text,
        "intent": intent,
        "emotion": emotion,
        "final_output": final_sentence
    }


# ---------- TEST ----------
if __name__ == "__main__":
    print("Assistive Communication System")
    print("------------------------------")

    user_text = input("Enter your thoughts: ")

    result = run_system(user_text)

    print("\n--- AI OUTPUT ---")
    print("Intent   :", result["intent"])
    print("Emotion  :", result["emotion"])
    print("Message  :", result["final_output"])
