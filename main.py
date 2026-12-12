
import os
from io import BytesIO

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Create FastAPI application
app = FastAPI(
    title="LearnMate",
    description="AI Powered Study Assistant",
    version="1.0.0"
)
# Store uploaded PDF text temporarily
uploaded_pdf_text = ""
# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to LearnMate!",
        "status": "Application is running successfully"
    }


# About endpoint
@app.get("/about")
def about():
    return {
        "project": "LearnMate",
        "purpose": "AI Powered Study Assistant",
        "developer": "Parvathy"
    }


# Question format
class Question(BaseModel):
    question: str


# Ask Gemini endpoint
@app.post("/ask")
def ask_question(data: Question):

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=data.question
        )

        return {
            "your_question": data.question,
            "answer": response.text,
            "message": "Answer generated successfully!"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# PDF Upload endpoint
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file"
        )

    contents = await file.read()

    try:
        pdf = PdfReader(BytesIO(contents))

        extracted_text = ""
    
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                extracted_text += text + "\n"
        global uploaded_pdf_text
        uploaded_pdf_text = extracted_text
        return {
            "filename": file.filename,
            "total_pages": len(pdf.pages),
            "total_characters": len(extracted_text),
            "preview": extracted_text[:500],
            "message": "PDF processed successfully!"
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Could not process PDF: {str(e)}"
        )
