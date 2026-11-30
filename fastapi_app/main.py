
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import fitz

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI()

# Store extracted PDF text
document_text = ""


# Home route
@app.get("/")
def home():
    return {"message": "PDF Question Answering API is running!"}


# PDF upload route
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    global document_text

    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Please upload a PDF file"}

    contents = await file.read()

    pdf = fitz.open(stream=contents, filetype="pdf")

    extracted_text = ""

    for page in pdf:
        extracted_text += page.get_text() + "\n"

    pdf.close()

    if not extracted_text.strip():
        return {"error": "No readable text found in PDF"}

    document_text = extracted_text

    return {
        "filename": file.filename,
        "message": "PDF uploaded successfully!",
        "total_characters": len(document_text)
    }


# Question model
class Question(BaseModel):
    question: str


# Question answering route
@app.post("/ask-question")
def ask_question(data: Question):

    if not document_text:
        return {"error": "Please upload a PDF first"}

    question = data.question.strip()

    if not question:
        return {"error": "Please enter a question"}

    # Split PDF text into sentences
    sentences = [
        sentence.strip()
        for sentence in document_text.replace("\n", " ").split(".")
        if sentence.strip()
    ]

    if not sentences:
        return {"error": "No text available for answering"}

    # Combine sentences and question
    corpus = sentences + [question]

    # Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(corpus)

    # Calculate cosine similarity
    similarity = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )

    # Find most relevant sentence
    best_index = similarity.argmax()

    best_score = similarity[0][best_index]

    answer = sentences[best_index]

    if best_score < 0.05:
        return {
            "question": question,
            "answer": "Sorry, no relevant answer was found in the PDF."
        }

    return {
        "question": question,
        "answer": answer,
        "similarity_score": round(float(best_score), 3)
    }