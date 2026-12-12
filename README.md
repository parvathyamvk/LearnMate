# 🎓 LearnMate
### Your AI-Powered Personal Study Assistant

**Learn smarter. Understand better. Prepare confidently.**

LearnMate is an AI-powered study assistant designed to make learning easier, more interactive, and more efficient. It aims to help students understand academic materials, explore complex topics, and prepare for examinations with the assistance of Artificial Intelligence.

Built using **Python, FastAPI, and Google's Gemini AI**, LearnMate is being developed as a platform where students can interact with their study materials and receive meaningful academic assistance.

---

## ✨ Project Overview

Students often spend significant time reading lengthy study materials, understanding difficult concepts, and preparing examination notes.

LearnMate aims to simplify this process by combining AI-powered assistance with document processing.

The long-term goal is to provide a single learning platform where students can upload academic documents, ask questions, generate understandable explanations, prepare examination-oriented notes, and practise through quizzes.

## 🚀 Key Features

### Implemented

| Feature | Description | Status |
|---|---|---|
| Gemini AI Integration | Connects the application with Google's Gemini API to generate AI responses. | ✅ Completed |
| PDF Upload | Accepts PDF documents through an API endpoint. | ✅ Completed |
| PDF Text Extraction | Extracts readable text from uploaded PDF files using PyPDF. | ✅ Completed |
| REST API | Provides backend endpoints using FastAPI. | ✅ Completed |

### Planned Features

| Feature | Description |
|---|---|
| Chat with PDF | Ask questions and receive answers based on uploaded study materials. |
| Smart Summarization | Generate simple-English summaries of academic documents. |
| Exam-Oriented Notes | Prepare detailed notes suitable for university examinations. |
| AI Quiz Generator | Generate multiple-choice questions from study materials. |
| Learning History | Save and revisit previous learning sessions. |
| Interactive Frontend | Build a user-friendly interface for interacting with LearnMate. |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Backend framework and REST API development |
| Google Gemini API | AI-powered response generation |
| PyPDF | PDF text extraction |
| Pydantic | Request data validation |
| Uvicorn | ASGI server |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and project management |

---

## 🏗️ System Architecture

LearnMate follows a backend architecture in which the API receives requests, processes uploaded documents, and communicates with the Gemini AI service.

```text
              STUDENT
                 |
                 v
          API REQUEST
                 |
                 v
        FASTAPI BACKEND
                 |
          +------+------+
          |             |
          v             v
      PDF UPLOAD     USER QUESTION
          |             |
          v             v
      PyPDF          GEMINI API
          |             |
          v             v
    TEXT EXTRACTION  AI RESPONSE
          |             |
          +------+------+
                 |
                 v
          API RESPONSE
```

*Note: This represents the current backend foundation and intended document-question-answering workflow. Full PDF-grounded question answering is still under development.*

---

## 📂 Project Structure

```text
LearnMate/
│
├── main.py             # Main FastAPI application
├── main_backup.py      # Backup of the backend code
│
├── test_gemini.py      # Gemini API testing
├── check_models.py     # Available Gemini model checking
│
├── requirements.txt    # Python dependencies
├── .gitignore          # Files excluded from Git
│
└── .env                # API key configuration (not uploaded)
```

---

## ⚙️ Getting Started

Follow these instructions to run LearnMate locally.

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/parvathyamvk/LearnMate.git
```

```bash
cd LearnMate
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Security Note:** Never commit your `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
python -m uvicorn main:app --reload
```

### 7. Access the Application

| Resource | URL |
|---|---|
| API Home | http://127.0.0.1:8000/ |
| API Information | http://127.0.0.1:8000/about |
| Interactive API Documentation | http://127.0.0.1:8000/docs |

---

## 🔌 API Endpoints

The current backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks application status |
| GET | `/about` | Displays project information |
| POST | `/ask` | Sends a question to Gemini AI |
| POST | `/upload` | Uploads a PDF and extracts its text |

Interactive testing is available through FastAPI Swagger documentation at `/docs`.

---

## 🗺️ Development Roadmap

LearnMate is being developed incrementally, with a focus on building a functional and useful learning platform.

- [x] Project initialization and backend setup
- [x] FastAPI integration
- [x] Gemini API connection
- [x] PDF upload functionality
- [x] PDF text extraction
- [ ] Question answering using uploaded PDF content
- [ ] PDF summarization
- [ ] Exam-oriented note generation
- [ ] AI-based quiz generation
- [ ] Frontend development
- [ ] Database integration and learning history
- [ ] Deployment

---

## 🔮 Future Scope

The future development of LearnMate focuses on creating a more complete and personalized learning experience.

Potential improvements include:

- Retrieval-Augmented Generation (RAG) for document-based question answering.
- Semantic search for finding relevant information within academic documents.
- Personalized learning assistance.
- Automatic generation of examination preparation materials.
- A responsive web interface.
- Secure user accounts and saved study sessions.

---

## 👩‍💻 Developer

**Parvathy A**

B.Tech – Computer Science and Engineering

GitHub: [@parvathyamvk](https://github.com/parvathyamvk)

**Project:** LearnMate – AI-Powered Study Assistant

---

## 📌 Project Status

🚧 **Currently Under Development**

LearnMate is an ongoing project. The backend foundation, Gemini API integration, and PDF processing functionality have been implemented. Additional AI-powered learning features and the frontend are planned for subsequent development.

---

### 💡 LearnMate
*Making learning simpler, smarter, and more accessible with AI.*