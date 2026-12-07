
import os
from google import genai
from dotenv import load_dotenv

# Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
gemini_client = genai.Client(api_key=api_key)


def analyze_text(text):

    if not text.strip():
        return "No text provided for analysis."

    prompt = f"""
    You are IntelliAssist AI, a text analysis assistant.

    Analyze the following text and provide:

    1. Sentiment Analysis:
       Classify the sentiment as Positive, Negative, or Neutral.
       Briefly explain why.

    2. Intent Analysis:
       Identify the main intention of the text.
       Examples include asking a question, requesting information,
       giving feedback, making a complaint, or expressing an opinion.

    3. Key Observations:
       Mention important details that support your analysis.

    Text:
    {text}
    """

    response = gemini_client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
