
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
else:
    try:
        print("Checking available Gemini models...\n")

        client = genai.Client(api_key=api_key)

        for model in client.models.list():

            if model.supported_actions and "generateContent" in model.supported_actions:
                print(model.name)

        print("\nModel checking completed!")

    except Exception as e:
        print("Error:", e)
