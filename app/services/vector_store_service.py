from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.core.config import settings
from app.services.embedding_service import EmbeddingService

class VectorStoreService:
    def __init__(self)->None:
        self.vector_store_dir = Path(settings.VECTOR_STORE_DIR)
        self.vector_store_dir.mkdir(parents=True, exist_ok=True)
        self.embedding_service = EmbeddingService()

    def save_document_chunks(self, document_id:str, chunks:list[Document])-> Path:
        if not chunks:
            raise ValueError("No chunks found for vector store creation.")

        embedding_model = self.embedding_service.get_embedding_model()

        vector_store = FAISS.from_documents(documents=chunks, embedding=embedding_model)

        document_vector_store_path = self.vector_store_dir / document_id

        vector_store.save(document_vector_store_path)

        return document_vector_store_path