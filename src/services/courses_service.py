import logging
from factories.RepositoryFactory import RepositoryFactory
from models.course_model import CourseModel

logger = logging.getLogger(__name__)

class CoursesService:
   def __init__(self, factory: RepositoryFactory):
      self.repo = factory.get_repository(CourseModel)

   def list_courses(self) -> list[CourseModel]:
      return self.repo.get_all()

   def get_course(self, course_id: int) -> CourseModel | None:
      """Fetch a course by its ID."""
      return self.repo.get_by_id(course_id)

   def create(self, course: CourseModel) -> int:
      """Create a new course."""
      return self.repo.create(course)

   def create_batch(self, courses: list[CourseModel]) -> list[int]:
      """Create multiple courses in a batch."""
      return self.repo.create_batch(courses)

   def update(self, course: CourseModel) -> int:
      """Update an existing course."""
      return self.repo.update(course)

   def delete(self, course_id: int) -> int:
      """Delete a course by its ID."""
      return self.repo.delete(course_id)
