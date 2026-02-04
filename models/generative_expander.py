from transformers import T5Tokenizer, T5ForConditionalGeneration

# Load model and tokenizer (first run will download model)
tokenizer = T5Tokenizer.from_pretrained("t5-small")
model = T5ForConditionalGeneration.from_pretrained("t5-small")


def generate_sentence_generative(user_text, intent, emotion):
    """
    Generate a natural sentence using a transformer model
    """

    # Prompt engineering (VERY IMPORTANT)
    prompt = (
    "You are an assistive communication system.\n"
    "Your task is to rewrite incomplete user input into ONE clear, simple sentence.\n"
    "Do NOT add medical advice.\n"
    "Do NOT exaggerate symptoms.\n"
    "Use calm and neutral language.\n\n"
    f"Emotion: {emotion}\n"
    f"Intent: {intent}\n"
    f"User input: {user_text}\n\n"
    "Clear sentence:"
)


    # Tokenize input
    input_ids = tokenizer.encode(prompt, return_tensors="pt", max_length=128, truncation=True)

    # Generate output
    output_ids = model.generate(
        input_ids,
        max_length=50,
        num_beams=4,
        early_stopping=True
    )

    # Decode output
    generated_text = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    return generated_text


# Test the model
if __name__ == "__main__":
    text = "head pain scared"
    intent = "health_issue"
    emotion = "fear"

    print("Generated Sentence:")
    print(generate_sentence_generative(text, intent, emotion))
