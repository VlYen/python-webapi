import logging
from models.course_model import CourseModel

logger = logging.getLogger(__name__)

class SqlLiteCoursesRepository:
   def __init__(self, connection):
      logger.info("Initializing SqlLiteCoursesRepository with provided connection.")
      if connection is None:
         logger.error("Connection cannot be None.")
         raise ValueError("Connection cannot be None.")
      self.connection = connection

   #--------------------------------------------------------------------
   def get_all(self) -> list[CourseModel]:
      cursor = None
      try:
         query = "SELECT * FROM Courses"

         cursor = self.connection.cursor()
         cursor.execute(query)  
         rows = cursor.fetchall()
         return [CourseModel(**dict(zip([column[0] for column in cursor.description], row))) for row in rows]
      except Exception as e:
         logger.error("Error occurred while listing classes: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def get_by_id(self, course_id) -> CourseModel | None:
      try:
         cursor = self.connection.cursor()

         query = "SELECT * FROM Courses WHERE Id = ?"
         cursor.execute(query, (course_id,))  # Adjust the query as needed
         row = cursor.fetchone()
         if row:
            # The ** is Python's dictionary unpacking operator.
            return CourseModel(**dict(zip([column[0] for column in cursor.description], row)))
         else:
            return None
      except Exception as e:
         logger.error("Error occurred while getting course by ID: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()

   #--------------------------------------------------------------------
   def create(self, course: CourseModel) -> int:
      """
      Creates a new course and returns the new course's ID.

      :param course:
         (CourseModel): The course data to insert.

      :return:
         int: The ID of the newly created course.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO Courses 
            (CourseName, Description, Instructor, StartDate, EndDate, Capacity, IsActive) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
         """
         cursor.execute(query,
            (course.CourseName, course.Description, course.Instructor, 
               course.StartDate, course.EndDate, 
               course.Capacity, course.IsActive)
         )
         self.connection.commit()
         return cursor.lastrowid
      except Exception as e:
         logger.error("Error occurred while creating course: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()               

   #--------------------------------------------------------------------
   def create_batch(self, courses: list[CourseModel]) -> list[int]:
      """
      Creates multiple courses in a batch and returns their IDs.

      :param courses:
         (list[CourseModel]): The list of course data to insert.

      :return:
         list[int]: The IDs of the newly created courses.

      :param courses:
         (list[CourseModel]): The list of courses to create.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO Courses 
            (CourseName, Description, Instructor, StartDate, EndDate, Capacity, IsActive) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
         """
         ids = []
         for course in courses:
            cursor.execute(query,
               (course.CourseName, course.Description, course.Instructor, 
                  course.StartDate, course.EndDate, 
                  course.Capacity, course.IsActive)
            )
            ids.append(cursor.lastrowid)
         self.connection.commit()
         return ids
      except Exception as e:
         logger.error("Error occurred while creating courses in batch: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()
   #--------------------------------------------------------------------
   def update(self, course: CourseModel) -> int:
      """
      Updates an existing course.

      :param course:
         (CourseModel): The course data to update.

      :return:
         int: The number of rows updated.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            UPDATE Courses 
            SET CourseName = ?, Description = ?, Instructor = ?, StartDate = ?, EndDate = ?, Capacity = ?, IsActive = ?
            WHERE Id = ?
         """ 
         cursor.execute(
               query,
               (course.CourseName, course.Description, course.Instructor, course.StartDate, course.EndDate, course.Capacity, course.IsActive, course.Id)
         )
         self.connection.commit()
         return cursor.rowcount  # Returns the number of rows updated
      except Exception as e:
         logger.error("Error occurred while updating course: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def delete(self, id: int) -> int:
      """
      Deletes a course by its ID.

      :param id:
         id (int): The ID of the course to delete.

      :return:
         int: The number of rows deleted.
      """
      try:
         cursor = self.connection.cursor()

         query = "DELETE FROM Courses WHERE Id = ?"
         cursor.execute(query, (id,))
         self.connection.commit()
         logger.info(f"Deleted course with ID {id}, rows affected: {cursor.rowcount}")
         return cursor.rowcount  # Returns the number of rows deleted
      except Exception as e:
         logger.error("Error occurred while deleting course: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()