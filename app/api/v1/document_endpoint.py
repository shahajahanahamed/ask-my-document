from fastapi import APIRouter, UploadFile, File, HTTPException
from starlette import status

from app.exception.exception import DocumentNotSupportedException
from app.schemas.document_schema import DocumentUploadResponse
from app.services.document_service import DocumentService

router = APIRouter(
    prefix="/document",
    tags=["Document"],
)

document_service = DocumentService()


@router.post("/upload", response_model=DocumentUploadResponse, status_code=status.HTTP_201_CREATED)
async def document_upload(file: UploadFile = File(...)) -> DocumentUploadResponse:
    try:
        return document_service.upload_document(file)
    except DocumentNotSupportedException as ex:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ex),
        ) from ex

    except ValueError as ex:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ex),
        ) from ex

    except FileNotFoundError as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(ex),
        ) from ex

    except RuntimeError as ex:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(ex),
        ) from ex
