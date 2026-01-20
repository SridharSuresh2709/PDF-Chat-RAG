import faiss
import numpy as np
import pickle
import os
from typing import List

class FAISSVectorStore:
    def __init__(self, embedding_dim: int):
        self.embedding_dim = embedding_dim
        self.index = faiss.IndexFlatIP(embedding_dim)
        self.text_chunks: List[str] = []

    def add_documents(self, embeddings: np.ndarray, texts: List[str]):
        if len(embeddings) != len(texts):
            raise ValueError("Embeddings and texts length mismatch")

        self.index.add(embeddings)
        self.text_chunks.extend(texts)

    def similarity_search(self, query_embedding: np.ndarray, top_k: int = 5) -> List[str]:
        query_embedding = np.expand_dims(query_embedding, axis=0)
        scores, indices = self.index.search(query_embedding, top_k)

        return [self.text_chunks[i] for i in indices[0] if i != -1]

    # ------------------ Persistence ------------------

    def save(self, path: str):
        os.makedirs(path, exist_ok=True)

        faiss.write_index(self.index, os.path.join(path, "index.faiss"))

        with open(os.path.join(path, "chunks.pkl"), "wb") as f:
            pickle.dump(self.text_chunks, f)

    @classmethod
    def load(cls, path: str, embedding_dim: int):
        index = faiss.read_index(os.path.join(path, "index.faiss"))

        with open(os.path.join(path, "chunks.pkl"), "rb") as f:
            text_chunks = pickle.load(f)

        store = cls(embedding_dim)
        store.index = index
        store.text_chunks = text_chunks

        return store
