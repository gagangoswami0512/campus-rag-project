# Campus RAG Chatbot

## Introduction

This is a Retrieval-Augmented Generation (RAG) project built using the Poornima University Curriculum and Syllabus PDF.

The idea behind this project is to make it easier for students to search and understand information from the university curriculum by asking questions in natural language instead of manually going through a large PDF.

I used Sentence Transformers to generate embeddings, FAISS for storing and retrieving relevant information, and explored Ollama for generating responses using an LLM.

## Technologies Used

- Python
- PyPDF
- Sentence Transformers
- FAISS
- NumPy
- Ollama
- Streamlit

## Project Structure

```text
campus-rag-chat/
│
├── data/
│   └── raw_pdfs/
│
├── ingest.py
├── chunks.py
├── embedding.py
├── vector_store.py
├── retriever.py
├── rag.py
├── ollama.py
├── frontend.py
│
├── requirements.txt
└── README.md
```

## How It Works

1. **PDF Ingestion:** Extracted text from the Poornima University Curriculum and Syllabus PDF using PyPDF.
2. **Text Chunking:** Divided the extracted text into smaller chunks for easier retrieval.
3. **Embedding Generation:** Used the `all-MiniLM-L6-v2` Sentence Transformer model to convert text chunks into numerical embeddings.
4. **Vector Storage:** Stored the embeddings in a FAISS index using `IndexFlatL2`.
5. **Retrieval:** Retrieved relevant chunks from the vector store based on the user's question.
6. **Response Generation:** Worked on integrating Ollama to generate answers using the retrieved context.

## Models and Libraries

| Component | Technology |
|---|---|
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Similarity Search | L2 Distance |
| PDF Processing | PyPDF |
| LLM Integration | Ollama |

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/gagangoswami0512/campus-rag-chat.git
cd campus-rag-chat
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the curriculum PDF

Place the university curriculum PDF inside:

```text
data/raw_pdfs/
```

### 5. Run the application

Run the ingestion and application scripts according to the current project workflow.

## What I Learned

- Understanding the Retrieval-Augmented Generation (RAG) pipeline.
- Extracting and processing information from PDF documents.
- Text chunking and semantic embeddings.
- Working with Sentence Transformers.
- Creating and searching vector indexes using FAISS.
- Understanding how retrieval connects with LLM-based response generation.

## Author

Gagan Goswami

GitHub: [gagangoswami0512](https://github.com/gagangoswami0512)
