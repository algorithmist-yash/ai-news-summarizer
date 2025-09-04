import os
from dotenv import load_dotenv
from openai import OpenAI
from transformers import pipeline

# --- Load Environment Variables ---
# This looks for the .env file in the project's root directory.
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# --- Initialize OpenAI Client ---
try:
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except Exception as e:
    print(f"Warning: Could not initialize OpenAI client. Check API key. Error: {e}")
    openai_client = None

# --- Initialize Local Hugging Face Pipeline ---
# This will trigger the model download immediately when the module is imported.
print("Initializing local summarizer model (this may take a moment on first run)...")
try:
    summarizer_local = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    print("Local summarizer model loaded successfully.")
except Exception as e:
    print(f"Error: Could not initialize local summarizer pipeline. Error: {e}")
    summarizer_local = None
print("-" * 20)

def summarize_with_openai(text, max_tokens=100):
    """Summarizes text using the OpenAI API."""
    if not openai_client:
        return "Error: OpenAI client is not initialized."
    try:
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful news summarizer."},
                {"role": "user", "content": f"Summarize the following news in 2-3 concise sentences:\n\n{text}"}
            ],
            max_tokens=max_tokens,
            temperature=0.5
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error during OpenAI API call: {str(e)}"

def summarize_with_local_model(text):
    """Summarizes text using a local Hugging Face model with dynamic length."""
    if not summarizer_local:
        return "Error: Local summarizer is not initialized."
    try:
        # Dynamically set summary length to be between 25% and 50% of the original text length.
        # This resolves the `max_length` warnings and improves summary quality.
        text_length = len(text.split())
        min_len = max(10, int(text_length * 0.25))
        max_len = max(20, int(text_length * 0.5))
        
        summary = summarizer_local(text, max_length=max_len, min_length=min_len, do_sample=False)
        return summary[0]['summary_text'].strip()
    except Exception as e:
        return f"Error during local summarization: {str(e)}"

def summarize_text(text, engine='local'):
    """Main wrapper function to select the summarization engine."""
    if engine == 'openai':
        return summarize_with_openai(text)
    elif engine == 'local':
        return summarize_with_local_model(text)
    else:
        return "Error: Invalid engine. Choose 'openai' or 'local'."