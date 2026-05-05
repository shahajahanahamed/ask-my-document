from pydantic import BaseModel


class DocumentUploadResponse(BaseModel):
    document_id: str
    file_name: str
    file_path: str
    status: str
    message: str
    total_pages: int
    total_chunks: int
    text_preview: str
