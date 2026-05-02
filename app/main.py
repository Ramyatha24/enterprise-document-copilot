from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from app.services.document_service import answer_from_document
import os

from app.services.document_service import answer_from_document

document_text_storage = ""

from app.utils.pdf_reader import extract_text_from_pdf
app = FastAPI(title="Enterprise Document Copilot")
class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "Enterprise Document Copilot is running"}

@app.post("/ask")
def ask_ai(request: PromptRequest):
    answer = f"You asked: {request.prompt}"

    return {
        "question": request.prompt,
        "answer": answer
    }

@app.post("/upload-pdf")
def upload_pdf(file: UploadFile = File(...)):
    global document_text_storage

    file_path = os.path.join("data", file.filename)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    extracted_text = extract_text_from_pdf(file_path)
    document_text_storage = extracted_text

    return {
        "message": "PDF uploaded successfully",
        "filename": file.filename,
        "preview_text": extracted_text[:500]
    }

@app.post("/ask-document")
def ask_document(request: PromptRequest):
    global document_text_storage

    answer = answer_from_document(
        request.prompt,
        document_text_storage
    )

    return {
        "question": request.prompt,
        "answer": answer
    }