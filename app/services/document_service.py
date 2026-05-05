import shutil
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings
from app.exception.exception import DocumentNotSupportedException
from app.schemas.document_schema import DocumentUploadResponse
from app.services.document_loader_service import DocumentLoaderService
from app.services.text_splitter_service import TextSplitterService


class DocumentService:
    ALLOWED_DOCUMENT_TYPE = {"application/pdf"}

    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.document_loader_service = DocumentLoaderService()
        self.text_splitter_service = TextSplitterService()

    def upload_document(self, file: UploadFile) -> DocumentUploadResponse:
        # Validating the uploaded file
        self._validate_pdf_file(file)

        # Creating a Document ID
        document_id = str(uuid4())

        # Getting document name
        original_document_name = file.filename or "unknown.pdf"

        safe_file_name = self._sanitize_file_name(document_id, original_document_name)

        file_path = self.upload_dir / safe_file_name

        self._save_uploaded_file(file=file, file_path=file_path)

        documents = self.document_loader_service.load_pdf(str(file_path))

        chunks = self.text_splitter_service.split_document(documents)

        text_preview = self._build_text_preview(chunks)

        return DocumentUploadResponse(
            document_id=document_id,
            file_name=original_document_name,
            file_path=str(file_path),
            status="Uploaded",
            message="File uploaded successfully",
            total_pages=len(documents),
            total_chunks=len(chunks),
            text_preview=text_preview,
        )

    def _validate_pdf_file(self, file: UploadFile) -> None:
        if file.content_type not in self.ALLOWED_DOCUMENT_TYPE:
            raise DocumentNotSupportedException(
                f"File type {file.content_type} is not supported."
            )

        if not file.filename:
            raise ValueError("Uploaded file must have a valid filename.")

        if not file.filename.endswith(".pdf"):
            raise ValueError("Uploaded file must have .pdf extension.")

    def _sanitize_file_name(self, document_id, original_document_name):
        sanitized_name = original_document_name.replace(" ", "_")
        return f"{document_id}_{sanitized_name}"

    def _save_uploaded_file(self, file: UploadFile, file_path: Path):
        try:
            with file_path.open(mode="wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
        except OSError as error:
            raise RuntimeError("Failed to save uploaded document.") from error

    def _build_text_preview(self, documents: list) -> str:
        extracted_text = "\n".join(document.page_content for document in documents)
        cleaned_text = " ".join(extracted_text.split())

        return cleaned_text[:500]
