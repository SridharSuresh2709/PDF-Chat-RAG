from typing import List
from backend.embeddings.embedder import Embedder
from backend.vectorstore.faiss_store import FAISSVectorStore

class Retriever:
    def __init__(self, embedder: Embedder, vector_store: FAISSVectorStore, top_k: int = 5):
        self.embedder = embedder
        self.vector_store = vector_store
        self.top_k = top_k

    def retrieve(self, query: str) -> List[str]:
        query_embedding = self.embedder.embed_query(query)
        return self.vector_store.similarity_search(query_embedding, top_k=self.top_k)
