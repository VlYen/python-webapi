import os
import logging
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Response, status

from models.vendor_model import VendorModel
from services.vendor_service import VendorService
from factories.repository_registry import get_repository_factory

router = APIRouter()
logger = logging.getLogger(__name__)

#--------------------------------------------------------------------
def get_vendor_service() -> VendorService:
    """Dependency function to provide a VendorService instance."""
    factory = get_repository_factory()
    try:
        return VendorService(factory)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))

#--------------------------------------------------------------------
@router.get("")
async def get_vendors(
    response: Response,
    service: VendorService = Depends(get_vendor_service)
    ):
    try:
        vendors : list[VendorModel] = service.list_vendors()

        data = {
            # "app": os.getenv("APP_NAME", "N/A"),
            # "version": os.getenv("VERSION", "N/A"),
            # "datetime_iso": datetime.now().isoformat(),
            "data": vendors
        }

        response.status_code = status.HTTP_200_OK  # Set the desired HTTP status code
        response.media_type = "application/json"
        return data
    except Exception as e:
        logger.error(f"Error occurred while getting vendors: {str(e)}")
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR  # Set the desired HTTP status code        
        return {"error": str(e)}          
    finally:
        pass

#--------------------------------------------------------------------
@router.get("/{vendor_id}")
def get_vendor(
        vendor_id: int, 
        response: Response,
        service: VendorService = Depends(get_vendor_service)
    ):
    try:
        vendor = service.get_vendor(vendor_id)
        data : dict = {
            # "app": os.getenv("APP_NAME", "N/A"),
            # "version": os.getenv("VERSION", "N/A"),
            # "datetime_iso": datetime.now().isoformat(),
        }        

        if vendor:
            response.status_code = status.HTTP_200_OK
            data["vendor"] = vendor
            return data
        else:
            response.status_code = status.HTTP_404_NOT_FOUND
            data["error"] = "Vendor not found"
            return data
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        data["error"] = str(e)
        return data

#--------------------------------------------------------------------
@router.post("")
def create(
    vendor: VendorModel, 
    response: Response,
    service: VendorService = Depends(get_vendor_service)
    ):
    try:
        vendor_id = service.create(vendor)
        response.status_code = status.HTTP_201_CREATED
        return {"id": vendor_id}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass        

#--------------------------------------------------------------------
@router.post("/batch")
def create_batch(
    vendors: list[VendorModel], 
    response: Response,
    service: VendorService = Depends(get_vendor_service)
    ):
    try:
        vendor_ids = service.create_batch(vendors)
        response.status_code = status.HTTP_201_CREATED
        return {"ids": vendor_ids}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass    

#--------------------------------------------------------------------
@router.put("")
def update(
    vendor: VendorModel, 
    response: Response,
    service: VendorService = Depends(get_vendor_service)
    ):
    try:
        rows_updated = service.update(vendor)
        if rows_updated > 0:
            response.status_code = status.HTTP_200_OK
            return {"message": "Vendor updated successfully"}
        else:
            response.status_code = status.HTTP_404_NOT_FOUND
            return {"error": "Vendor not found"}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass 

#--------------------------------------------------------------------
@router.delete("/{vendor_id}")
def delete(
   vendor_id: int, 
   response: Response,
   service: VendorService = Depends(get_vendor_service)
   ):
   try:
      rows_deleted = service.delete(vendor_id)
      if rows_deleted > 0:
         response.status_code = status.HTTP_200_OK
         return {"message": "Vendor deleted successfully"}
      else:
         response.status_code = status.HTTP_404_NOT_FOUND
         return {"error": "Vendor not found"}
   except Exception as e:
      response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
      return {"error": str(e)}
   finally:
      pass