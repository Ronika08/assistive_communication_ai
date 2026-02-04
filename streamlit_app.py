# streamlit_app.py
# Streamlit UI for Assistive Communication System

import streamlit as st

from app import run_system

# Page config
st.set_page_config(
    page_title="Assistive Communication AI",
    page_icon="🧠",
    layout="centered"
)

# Title
st.title("🧠 Assistive Communication System")
st.subheader("Giving Voice to Unspoken Thoughts")

st.write(
    "This system helps convert incomplete or unclear thoughts into clear sentences "
    "by understanding **intent** and **emotion** using AI."
)

# Input box
user_input = st.text_area(
    "Enter your thoughts:",
    placeholder="Example: head pain scared",
    height=100
)

# Button
if st.button("Generate Message"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        with st.spinner("Analyzing with AI..."):
            result = run_system(user_input)

        st.success("Message Generated Successfully!")

        # Display results
        st.markdown("### 🔍 Analysis Results")
        st.write(f"**Cleaned Text:** {result['clean_text']}")
        st.write(f"**Predicted Intent:** {result['intent']}")
        st.write(f"**Detected Emotion:** {result['emotion']}")

        st.markdown("### 💬 Final Message")
        st.info(result["final_output"])

# Footer
st.markdown("---")
st.caption("AI-based Assistive Communication System | NLP • ML • Deep Learning • Generative AI")
