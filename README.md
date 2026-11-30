# DocuMind AI – PDF Question Answering System

DocuMind AI is an intelligent PDF Question Answering System that allows users to upload PDF documents and ask questions related to their content.

The system extracts text from PDF documents and uses Natural Language Processing (NLP) techniques to identify the most relevant answer.

## Features

- Upload PDF documents.
- Extract text using PyMuPDF.
- Ask questions about uploaded documents.
- NLP-based information retrieval.
- TF-IDF vectorization.
- Cosine similarity for finding relevant answers.
- Display answers with similarity scores.
- Django-based user interface.
- FastAPI-based backend.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Frontend and web application |
| FastAPI | Backend API |
| PyMuPDF | PDF text extraction |
| Scikit-learn | NLP and similarity calculation |
| TF-IDF | Text vectorization |
| HTML | Web structure |
| CSS | Interface design |

## Project Architecture

User → Django Frontend → FastAPI Backend → PDF Text Extraction → TF-IDF → Cosine Similarity → Answer Display

## Project Structure

```text
pdf_question_answering/
│
├── django_app/
│   ├── config/
│   ├── qa/
│   │   ├── static/
│   │   ├── templates/
│   │   ├── views.py
│   │   └── urls.py
│   └── manage.py
│
├── fastapi_app/
│   └── main.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd pdf_question_answering
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

### Start FastAPI

Open the first terminal:

```bash
cd fastapi_app
uvicorn main:app --reload --port 8001
```

API documentation:

http://127.0.0.1:8001/docs

### Start Django

Open a second terminal:

```bash
cd django_app
python manage.py migrate
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## How It Works

1. User uploads a PDF document.
2. FastAPI receives the document.
3. PyMuPDF extracts the text.
4. The user enters a question.
5. TF-IDF converts sentences and questions into numerical vectors.
6. Cosine similarity identifies the most relevant sentence.
7. The application displays the answer and similarity score.

## Future Improvements

- Support multiple PDF documents.
- Improve answer extraction.
- Add conversation history.
- Implement advanced NLP models.
- Add user authentication.

## Author

Shubhanshu Shukla

B.Tech – Computer Science and Engineering (Data Science)

IIST Indore