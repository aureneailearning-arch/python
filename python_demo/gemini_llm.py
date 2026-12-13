import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads the .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def summarize(text):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Tell me about light motor vehicles based on provided context tell me not more than 3 lines:\n\n{text}",
    )
    return response.text
