# 📄 Chat with Your PDF — RAG using Ollama

A chat-based Retrieval-Augmented Generation (RAG) system that allows users to upload a PDF document and interact with it using natural language. The system uses **local open-source LLMs via Ollama**, ensuring complete data privacy and offline capability.

---

## 🚀 Features

- 📂 **PDF Upload:** Upload any PDF and index it for chatting.
- 💬 **Chat Interface:** ChatGPT-like user experience built with Streamlit.
- 🧠 **RAG (Retrieval-Augmented Generation):** Retrieves relevant context from the document before generating answers.
- 🔒 **Privacy Focused:** All processing happens locally on your machine.
- 🤖 **Local LLM:** Powered by Ollama (Default: Mistral).
- 🔄 **Dynamic Reset:** Upload new documents anytime to reset the context.

---

## 🏗️ Architecture Overview

The system follows a standard RAG pipeline:

```mermaid
graph TD
    A[PDF Document] --> B[Text Chunking]
    B --> C[Sentence Embeddings]
    C --> D[FAISS Vector Store]
    E[User Query] --> F[Vector Search]
    D --> F
    F --> G[Context + Prompt]
    G --> H[Ollama LLM - Mistral]
    H --> I[Answer]
🧠 Tech Stack
Frontend/UI: Streamlit
Embeddings: SentenceTransformers (HuggingFace)
Vector Database: FAISS (Facebook AI Similarity Search)
LLM Inference: Ollama
Language: Python 3.10+
⚙️ Setup Instructions
1️⃣ Create virtual environment
code
Bash
python -m venv venv
# Linux/macOS
source venv/bin/activate   
# Windows
venv\Scripts\activate
2️⃣ Install dependencies
code
Bash
pip install -r requirements.txt
3️⃣ Run Ollama
Ensure Ollama is installed and running, then pull the model:
code
Bash
ollama run mistral
4️⃣ Start the app
code
Bash
streamlit run app.py
🧪 Usage
Upload a PDF: Use the sidebar or main upload area to provide a document.
Wait for Indexing: The system will split the text into chunks and create embeddings.
Start Chatting: Ask specific questions about the document’s content.
New Document: Simply upload a new file to clear the previous session.
📌 Implementation Notes
Single-document scoped: Optimized for high-accuracy retrieval from a single file.
Multi-PDF support: Can be extended by updating the FAISS index management.
Local Inference: Response time depends on your local hardware (GPU/CPU).
👤 Author
Sridhar S
Data Science | NLP | RAG Systems
![alt text](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)
📢 Repository Metadata
Description:
Chat-based PDF Question Answering system using Retrieval-Augmented Generation (RAG) with local LLMs via Ollama.
Topics:
rag, nlp, ollama, faiss, streamlit, llm, pdf-chat, open-source
code
Code
