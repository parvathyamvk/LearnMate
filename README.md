# LearnMate – AI-Powered Study Assistant

LearnMate is an AI-powered study assistant designed to help students understand and learn from their study materials using artificial intelligence.

The project uses Python, FastAPI, and Google's Gemini API to provide AI-generated responses. It also supports PDF uploading and text extraction.

## 🚀 Features

- **AI Integration:** Uses Google Gemini API to generate responses to student questions.
- **PDF Upload:** Allows users to upload PDF documents.
- **PDF Text Extraction:** Extracts text from uploaded PDF files.
- **REST API:** Provides API endpoints using FastAPI.

## 🛠️ Technologies Used

- Python
- FastAPI
- Google Gemini API
- Pypdf
- Pydantic
- Uvicorn

## 📂 Project Structure

```text
LearnMate/
│
├── main.py
├── main_backup.py
├── test_gemini.py
├── check_models.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/parvathyamvk/LearnMate.git
cd LearnMate
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own Gemini API key.

**Important:** Never upload your `.env` file or share your API key publicly.

### 6. Run the application

```bash
python -m uvicorn main:app --reload
```

### 7. Open the API documentation

Visit:

http://127.0.0.1:8000/docs

## 📌 Project Status

The backend foundation is implemented, including Gemini API integration, PDF uploading, and PDF text extraction.

Additional features such as PDF-based question answering, summaries, exam-oriented notes, and quiz generation are planned for future development.

## 👩‍💻 Developer

**Parvathy A**

GitHub: https://github.com/parvathyamvk

---

*LearnMate – Making learning smarter with AI.*