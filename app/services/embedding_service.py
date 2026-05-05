from langchain_community.embeddings import HuggingFaceEmbeddings

from app.core.config import settings


class EmbeddingService:
    def __init__(self) -> None:
        self.embedding_model = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL_NAME)

    def get_embedding_model(self) -> HuggingFaceEmbeddings:
        return self.embedding_model
