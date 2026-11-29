import logging
from fastapi import APIRouter, Depends, HTTPException, Response, status

from models.course_model import CourseModel
from routers.student_controller import get_student_service
from services.courses_service import CoursesService
from factories.repository_registry import get_repository_factory

router = APIRouter()
logger = logging.getLogger(__name__)

#--------------------------------------------------------------------
def get_courses_service() -> CoursesService:
    """Dependency function to provide a CoursesService instance."""
    factory = get_repository_factory()
    try:
        return CoursesService(factory)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc))

#--------------------------------------------------------------------
@router.get("")
async def get_coursees(
    response: Response,
    service: CoursesService = Depends(get_courses_service)
    ):
    try:
        records : list[CourseModel] = service.list_courses()

        data = {
            # "app": os.getenv("APP_NAME", "N/A"),
            # "version": os.getenv("VERSION", "N/A"),
            # "datetime_iso": datetime.now().isoformat(),
            "data": records
        }

        response.status_code = status.HTTP_200_OK  # Set the desired HTTP status code
        response.media_type = "application/json"
        return data
    except Exception as e:
        logger.error(f"Error occurred while getting available courses: {str(e)}")
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR  # Set the desired HTTP status code        
        return {"error": str(e)}          
    finally:
        pass

#--------------------------------------------------------------------
@router.get("/{id}")
def get_course(
        id: int, 
        response: Response,
        service: CoursesService = Depends(get_courses_service)
    ):
    try:
        course = service.get_course(id)
        data : dict = {
            # "app": os.getenv("APP_NAME", "N/A"),
            # "version": os.getenv("VERSION", "N/A"),
            # "datetime_iso": datetime.now().isoformat(),
        }        

        if course:
            response.status_code = status.HTTP_200_OK
            data["course"] = course
            return data
        else:
            response.status_code = status.HTTP_404_NOT_FOUND
            data["error"] = "Course not found"
            return data
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        data["error"] = str(e)
        return data    

#--------------------------------------------------------------------
@router.post("")
def create(
    course: CourseModel, 
    response: Response,
    service: CoursesService = Depends(get_courses_service)
    ):
    try:
        class_id = service.create(course)
        response.status_code = status.HTTP_201_CREATED
        return {"id": class_id}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass       

#--------------------------------------------------------------------
@router.post("/batch")
def create_bulk(
    courses: list[CourseModel], 
    response: Response,
    service: CoursesService = Depends(get_courses_service)
    ):
    try:
        class_ids = service.create_batch(courses)
        response.status_code = status.HTTP_201_CREATED
        return {"ids": class_ids}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass

#--------------------------------------------------------------------
@router.put("")
def update(
    course: CourseModel, 
    response: Response,
    service: CoursesService = Depends(get_courses_service)
    ):
    try:
        rows_updated = service.update(course)
        if rows_updated > 0:
            response.status_code = status.HTTP_200_OK
            return {"message": "Course updated successfully"}
        else:
            response.status_code = status.HTTP_404_NOT_FOUND
            return {"error": "Course not found"}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}
    finally:
        pass     

#--------------------------------------------------------------------
@router.delete("/{course_id}")
def delete(
   course_id: int, 
   response: Response,
   service: CoursesService = Depends(get_courses_service)
   ):
   try:
      rows_deleted = service.delete(course_id)
      if rows_deleted > 0:
         response.status_code = status.HTTP_200_OK
         return {"message": "Course deleted successfully"}
      else:
         response.status_code = status.HTTP_404_NOT_FOUND
         return {"error": "Course not found"}
   except Exception as e:
      response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
      return {"error": str(e)}
   finally:
      pass    