import os
from google import genai
from dotenv import load_dotenv

from document_processor import extract_text

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
gemini_client = genai.Client(api_key=api_key)

def summarize_document(file_path):

    # Step 1: Extract text from the document
    text = extract_text(file_path)

    if not text.strip():
        return "No text found in the document."

    # Step 2: Create a prompt for Gemini
    prompt = f"""
    You are IntelliAssist AI, an intelligent document summarisation assistant.

    Summarise the following document.

    Structure your response into three sections:

    1. Overall Summary:
       Give a concise explanation of the document.

    2. Important Points:
       List the most important ideas and information.

    3. Key Concepts:
       Explain important technical terms and concepts.

    Document:
    {text}
    """

    try:
        response = gemini_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Gemini API Error:", e)
        return "Summarisation is temporarily unavailable. Please try again in a few minutes."