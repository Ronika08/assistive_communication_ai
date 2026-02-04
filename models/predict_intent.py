import pickle
from nlp.preprocess import preprocess_text

# Load trained model and vectorizer
with open("models/intent_model/intent_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/intent_model/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

def predict_intent(text):
    clean_text = preprocess_text(text)
    vector = vectorizer.transform([clean_text])
    prediction = model.predict(vector)
    return prediction[0]


# Test
if __name__ == "__main__":
    test_input = "head pain scared"
    print("Input:", test_input)
    print("Predicted Intent:", predict_intent(test_input))
