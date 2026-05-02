from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

def answer_from_document(question: str, document_text: str) -> str:
    lines = [line.strip() for line in document_text.split("\n") if line.strip()]

    if not lines:
        return "No content found in document."

    question_embedding = model.encode([question])
    line_embeddings = model.encode(lines)

    similarities = cosine_similarity(question_embedding, line_embeddings)[0]

    best_index = similarities.argmax()

    return f"Best answer from document: {lines[best_index]}"