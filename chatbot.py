import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ---------------- Chat Response ---------------- #

def ask_gemini(question):
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=question
    )
    return response.text


# ---------------- Conversation Summary ---------------- #

def summarize_conversation(conversation):

    prompt = f"""
You are an AI assistant.

Summarize the following conversation in bullet points.

Mention only the important information like:

- User's Name
- User's Interests
- User's Favourite Things
- User's Goals
- Important Personal Information

Conversation:

{conversation}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text