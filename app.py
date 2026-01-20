import streamlit as st
import tempfile
import os
import shutil

from backend.ingestion.pdf_loader import load_pdf_text
from backend.ingestion.chunker import chunk_text
from backend.embeddings.embedder import Embedder
from backend.vectorstore.faiss_store import FAISSVectorStore
from backend.retrieval.retriever import Retriever
from backend.generation.ollama_llm import OllamaLLM
from backend.pipeline.rag_pipeline import RAGPipeline

# ------------------ Page Config ------------------
st.set_page_config(page_title="PDF Chat RAG", layout="centered")
st.title("📄 Chat with your PDF")

INDEX_PATH = "stored_index"

# ------------------ Session State ------------------
if "index_ready" not in st.session_state:
    st.session_state.index_ready = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_doc" not in st.session_state:
    st.session_state.current_doc = None

embedder = Embedder()

# ------------------ Sidebar (Controls + Status) ------------------
with st.sidebar:
    st.header("📂 Document")

    uploaded_file = st.file_uploader(
        "Upload a PDF (new upload resets chat)",
        type="pdf"
    )

    if uploaded_file:
        # Reset if new document uploaded
        if st.session_state.current_doc != uploaded_file.name:
            st.session_state.messages = []
            st.session_state.index_ready = False
            st.session_state.current_doc = uploaded_file.name

            if os.path.exists(INDEX_PATH):
                shutil.rmtree(INDEX_PATH)

            with st.spinner("Indexing document..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.read())
                    pdf_path = tmp.name

                text = load_pdf_text(pdf_path)
                chunks = chunk_text(text)
                embeddings = embedder.embed_documents(chunks)

                vector_store = FAISSVectorStore(
                    embedding_dim=embeddings.shape[1]
                )
                vector_store.add_documents(embeddings, chunks)
                vector_store.save(INDEX_PATH)

            st.session_state.index_ready = True
            st.success("Document indexed successfully")

    st.divider()

    st.subheader("📌 Status")
    if st.session_state.index_ready:
        st.success("Ready to chat")
        st.caption(f"Document: {st.session_state.current_doc}")
    else:
        st.warning("No document indexed")

    if st.button("🔄 Reset System"):
        st.session_state.messages = []
        st.session_state.index_ready = False
        st.session_state.current_doc = None
        if os.path.exists(INDEX_PATH):
            shutil.rmtree(INDEX_PATH)
        st.rerun()

# ------------------ Chat Mode ------------------
if st.session_state.index_ready:
    vector_store = FAISSVectorStore.load(
        INDEX_PATH,
        embedding_dim=embedder.embed_query("test").shape[0]
    )

    retriever = Retriever(embedder, vector_store)
    llm = OllamaLLM(model_name="mistral")
    rag = RAGPipeline(retriever, llm)

    # Show chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if prompt := st.chat_input("Ask a question about the document..."):
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        chat_history = [
            f"{m['role']}: {m['content']}"
            for m in st.session_state.messages[:-1]
        ]

        answer = rag.answer(prompt, chat_history)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.markdown(answer)

else:
    st.info("👈 Upload a PDF to start chatting")
