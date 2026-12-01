import logging
from fastapi import APIRouter, Response, status, Depends, HTTPException

from models.table_reset_model import TableResetModel
from services.table_reset_service import TableResetService

router = APIRouter()
logger = logging.getLogger(__name__)

#--------------------------------------------------------------------
def get_reset_service() -> TableResetService:
    """Dependency function to provide a TableResetService instance."""
    try:
        return TableResetService()
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))

#--------------------------------------------------------------------
@router.delete("")
def delete(
   model: TableResetModel, 
   response: Response,
   service: TableResetService = Depends(get_reset_service)
   ):
    try:
        service.reset_table(model)
        response.status_code = status.HTTP_200_OK  # Set the desired HTTP status code
        response.media_type = "application/json"      
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass