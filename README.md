# Giving Voice to Unspoken Thoughts

An AI-based Assistive Communication and Expression System  
*NLP and Deep Learning powered platform for speech-impaired and neurodiverse individuals*

---

## Project Overview

Many individuals face difficulty expressing their thoughts, emotions, or health concerns due to conditions such as speech impairment, autism spectrum disorder, anxiety, or temporary speech loss.

This project presents an AI-based assistive communication system that converts incomplete or fragmented user input into clear, emotionally aware sentences. The system helps caregivers, doctors, or family members better understand the user’s condition and feelings.

---

## Key Features

- Accepts incomplete or keyword-based text input  
- Cleans and preprocesses text using NLP techniques  
- Predicts user intent using Machine Learning  
- Detects emotional state using a Deep Learning transformer model  
- Generates clear and meaningful sentences using Generative AI  
- Interactive web interface built with Streamlit  
- Fully offline implementation with no API keys required  

---

## System Architecture

User Input
↓
NLP Preprocessing (Tokenization, Stopword Removal, Lemmatization)
↓
Intent Classification (Machine Learning)
↓
Emotion Detection (Deep Learning – Transformer)
↓
Sentence Expansion (Generative AI)
↓
Clear, Human-Readable Output

yaml
Copy code

---

## Technologies Used

- Python 3  
- NLTK – Text preprocessing  
- Scikit-learn – Intent classification  
- Hugging Face Transformers – Emotion detection and sentence generation  
- PyTorch (used internally by transformer models)  
- Streamlit – Web-based user interface  

---

## Project Structure

assistive_communication_ai/
│
├── data/
│ ├── intents.csv
│ └── emotions.csv
│
├── models/
│ ├── intent_model/
│ ├── emotion_model/
│ ├── generative_expander.py
│ ├── predict_intent.py
│ └── predict_emotion.py
│
├── nlp/
│ └── preprocess.py
│
├── app.py
├── streamlit_app.py
├── requirements.txt
└── README.md

yaml
Copy code

---

## How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
2. Run the Streamlit application
bash
Copy code
streamlit run streamlit_app.py
Example Input and Output
Input

bash
Copy code
head pain scared
Output

bash
Copy code
I am feeling scared because my head has been hurting.
Use Cases
Assistive communication for speech-impaired individuals

Healthcare communication support

Mental health and emotional expression

Human-centered AI applications

Future Enhancements
Avatar-based expression

Text-to-Speech output

Multilingual language support

Sign language animation

Author
Ronika S
AI and Software Development Enthusiast