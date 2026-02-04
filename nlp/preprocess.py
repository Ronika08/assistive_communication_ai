# NLP preprocessing file
# This file cleans and prepares user input text

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import string

# Download required NLTK data (run only first time)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Initialize tools
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()


def preprocess_text(text):
    """
    This function takes raw user input and returns cleaned text
    """

    # 1. Convert text to lowercase
    text = text.lower()

    # 2. Remove punctuation (.,!? etc.)
    text = text.translate(str.maketrans('', '', string.punctuation))

    # 3. Tokenize text (split into words)
    tokens = word_tokenize(text)

    # 4. Remove stopwords (is, the, am, etc.)
    tokens = [word for word in tokens if word not in stop_words]

    # 5. Lemmatization (convert words to base form)
    tokens = [lemmatizer.lemmatize(word) for word in tokens]

    # 6. Join words back into a sentence
    cleaned_text = " ".join(tokens)

    return cleaned_text


# Testing the function
if __name__ == "__main__":
    sample_input = "Head pain!!! I am very scared and tired"
    print("Original:", sample_input)
    print("Processed:", preprocess_text(sample_input))
