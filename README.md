# Enterprise Document Copilot

> A FastAPI-based AI system for querying documents using natural language.

Enterprise Document Copilot is an AI-powered backend application that allows users to upload PDF documents and ask questions based on their content. The system processes the document, extracts text, and generates context-aware responses using natural language queries.

## Live API Docs

Run the application locally and open:
[Open API Docs](http://127.0.0.1:8000/docs)

---

## Overview

This project demonstrates how to build a simple document-based AI system using Python and FastAPI. It focuses on practical implementation of API development, document parsing, and AI-driven response generation.

---

## Features

- Upload PDF documents  
- Extract text from uploaded files  
- Ask questions based on document content  
- Generate responses using AI  
- REST API built with FastAPI  
- Modular project structure  

---

## Tech Stack

- Python  
- FastAPI  
- Uvicorn  
- Pydantic  
- PyPDF  
- Generative AI concepts  

---

## Project Structure

```
aip/
│── app/
│   ├── main.py
│   ├── services/
│   └── utils/
│
│── data/
│── requirements.txt
│── README.md
│── .gitignore

```
---

## How to Run

1. Clone the repository
   
```
git clone https://github.com/Ramyatha24/enterprise-document-copilot.git
cd enterprise-document-copilot
```

2. Create a virtual environment

```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Run the application

```
uvicorn app.main:app --reload
```

5. Open API documentation

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

- **GET /**  
  Returns a basic health check response  

- **POST /upload-pdf**  
  Upload a PDF and extract text  

- **POST /ask**  
  Ask general questions  

- **POST /ask-document**  
  Ask questions based on uploaded document content  

---

## Example Use Case

Upload a document such as a payslip or company policy and ask:

- What is my employee code?  
- What are my benefits?  

The system retrieves relevant information from the document and returns an answer.

---

## Learning Outcomes

- Built REST APIs using FastAPI  
- Worked with file handling and PDF parsing  
- Implemented AI-based response handling  
- Designed a modular backend structure  

---

## Future Improvements

- Add semantic search using embeddings  
- Integrate a vector database such as FAISS  
- Improve response accuracy  
- Deploy the application  

---

## Author

Ramyatha Balaraju  
https://github.com/Ramyatha24