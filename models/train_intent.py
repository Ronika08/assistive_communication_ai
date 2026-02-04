import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from nlp.preprocess import preprocess_text

# Load dataset
data = pd.read_csv("data/intents.csv")

# Preprocess text
data["clean_text"] = data["text"].apply(preprocess_text)

# Convert text to numerical form
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["clean_text"])

# Labels
y = data["intent"]

# Train ML model
model = LogisticRegression()
model.fit(X, y)

# Save model and vectorizer
with open("models/intent_model/intent_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("models/intent_model/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Intent classification model trained and saved successfully")
