from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextSplitterService:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200) -> None:
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def split_document(self, documents: list[Document]) -> list[Document]:
        if not documents:
            raise ValueError("No documents found for text splitting.")

        chunks = self.text_splitter.split_documents(documents)

        if not chunks:
            raise ValueError("No chunks could be created from the document.")

        return chunks