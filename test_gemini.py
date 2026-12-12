
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")

else:
    try:
        print("Connecting to Gemini...")

        client = genai.Client(
            api_key=api_key,
            http_options={"timeout": 30000}
        )

        print("Sending question to Gemini...")

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents="Explain Artificial Intelligence in simple English."
        )

        print("\nGemini's Answer:\n")
        print(response.text)

    except Exception as e:
        print("\nError occurred:")
        print(e)
