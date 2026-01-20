# PDF RAG - Retrieval-Augmented Generation Application

A powerful Retrieval-Augmented Generation (RAG) system that enables intelligent querying and conversation over PDF documents using local LLMs and semantic search.

## 🌟 Features

- **PDF Processing**: Load and process PDF documents with intelligent text extraction
- **Semantic Search**: FAISS-based vector store for efficient document retrieval
- **Local LLM Integration**: Uses Ollama for running language models locally
- **RAG Pipeline**: Complete pipeline for document ingestion, embedding, retrieval, and generation
- **FastAPI Backend**: RESTful API for seamless integration
- **Text Preprocessing**: Automatic text cleaning and chunking for optimal processing

## 🏗️ Architecture

```
PDF RAG
├── Ingestion Layer
│   ├── PDF Loading (pdf_loader.py)
│   ├── Text Cleaning (text_cleaner.py)
│   └── Chunking (chunker.py)
├── Embedding Layer
│   └── Embedder (embedder.py)
├── Retrieval Layer
│   ├── FAISS Vector Store (faiss_store.py)
│   └── Retriever (retriever.py)
├── Generation Layer
│   ├── Ollama LLM Integration (ollama_llm.py)
│   └── Prompt Templates (prompt_template.py)
├── Pipeline
│   └── RAG Pipeline (rag_pipeline.py)
└── API
    └── FastAPI Application (app.py)
```

## 📋 Project Structure

```
PDF_RAG/
├── app.py                          # Main FastAPI application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .gitignore                      # Git ignore configuration
├── stored_index/                   # FAISS index storage
│   └── index.faiss                 # Vector index
└── backend/
    ├── embeddings/
    │   └── embedder.py            # Embedding generation
    ├── generation/
    │   ├── ollama_llm.py          # Ollama LLM wrapper
    │   └── prompt_template.py     # Prompt management
    ├── ingestion/
    │   ├── chunker.py             # Document chunking
    │   ├── pdf_loader.py          # PDF processing
    │   └── text_cleaner.py        # Text preprocessing
    ├── pipeline/
    │   └── rag_pipeline.py        # RAG workflow orchestration
    ├── retrieval/
    │   └── retriever.py           # Document retrieval logic
    ├── utils/
    │   └── config.py              # Configuration management
    └── vectorstore/
        └── faiss_store.py         # FAISS vector store
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Ollama (for running local LLMs)
- Virtual environment manager (venv or conda)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/SridharSuresh2709/PDF-Chat-RAG.git
   cd PDF_RAG
   ```

2. **Create virtual environment** (if not already created)
   ```bash
   python -m venv rag
   ```

3. **Activate virtual environment**
   - Windows:
     ```bash
     rag\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source rag/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Setup Ollama**
   - Download and install Ollama from [ollama.ai](https://ollama.ai)
   - Pull a model: `ollama pull mistral`

### Running the Application

1. **Start Ollama** (in a separate terminal)
   ```bash
   ollama run mistral
   ```

2. **Run the FastAPI server**
   ```bash
   python app.py
   ```

3. **Access the API**
   - API will be available at: `http://localhost:8000`
   - Swagger documentation: `http://localhost:8000/docs`

## 📚 Usage

### Basic Example

```python
from backend.pipeline.rag_pipeline import RAGPipeline

# Initialize the pipeline
pipeline = RAGPipeline()

# Load and process documents
pipeline.load_documents("path/to/pdf.pdf")

# Query the system
response = pipeline.query("What is the main topic?")
print(response)
```

### API Endpoints

#### Upload and Process PDF
```bash
POST /upload
Content-Type: multipart/form-data
- file: <pdf_file>
```

#### Query Documents
```bash
POST /query
{
  "query": "Your question here",
  "top_k": 3
}
```

#### Health Check
```bash
GET /health
```

## 🔧 Configuration

Edit `backend/utils/config.py` to customize:

- **Model Parameters**: LLM model name, temperature, max tokens
- **Embedding Settings**: Embedding model and dimensions
- **Chunking Options**: Chunk size and overlap
- **FAISS Settings**: Index parameters and similarity threshold

Example configuration:
```python
OLLAMA_MODEL = "mistral"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K_RETRIEVAL = 5
```

## 🔄 Workflow

1. **Document Ingestion**
   - PDF files are loaded and parsed
   - Text is extracted and cleaned

2. **Chunking**
   - Documents are split into manageable chunks
   - Overlap is maintained for context preservation

3. **Embedding**
   - Text chunks are converted to embeddings
   - Embeddings are stored in FAISS vector store

4. **Retrieval**
   - User query is embedded
   - Similar documents are retrieved using semantic search

5. **Generation**
   - Retrieved context is combined with user query
   - Ollama generates contextual response

## 📦 Dependencies

Key packages used:
- `fastapi` - Web framework
- `faiss-cpu` - Vector search library
- `transformers` - Embedding models
- `ollama` - Local LLM integration
- `pydantic` - Data validation
- `streamlit` - Optional UI

See `requirements.txt` for complete list with versions.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Sridhar Suresh**

- GitHub: [@SridharSuresh2709](https://github.com/SridharSuresh2709)

## 🆘 Troubleshooting

### Ollama Connection Issues
- Ensure Ollama is running: `ollama serve`
- Check if Ollama is listening on the correct port (default: 11434)

### FAISS Index Issues
- Delete `stored_index/` directory and recreate it
- Ensure sufficient disk space for index storage

### Memory Issues
- Reduce `CHUNK_SIZE` in configuration
- Reduce `TOP_K_RETRIEVAL` value
- Use a smaller embedding model

## 📖 Additional Resources

- [Ollama Documentation](https://ollama.ai)
- [FAISS Guide](https://github.com/facebookresearch/faiss)
- [Sentence Transformers](https://www.sbert.net/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

**Last Updated**: January 2026
