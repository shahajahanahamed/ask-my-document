from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class DocumentLoaderService:

    def load_pdf(self, file_path: str) -> list[Document]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File does not exist: {file_path}")

        loader = PyPDFLoader(str(path))

        documents = loader.load()

        if not documents:
            raise ValueError("No text could be extracted from the PDF.")

        return documents

