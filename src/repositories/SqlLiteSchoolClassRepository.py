import logging
from models.school_class_model import SchoolClassModel

logger = logging.getLogger(__name__)

class SqlLiteSchoolClassRepository:
   def __init__(self, connection):
      logger.info("Initializing SqlLiteSchoolClassRepository with provided connection.")
      if connection is None:
         logger.error("Connection cannot be None.")
         raise ValueError("Connection cannot be None.")
      self.connection = connection

   #--------------------------------------------------------------------
   def get_all(self) -> list[SchoolClassModel]:
      cursor = None
      try:
         query = "SELECT * FROM SchoolClasses"

         cursor = self.connection.cursor()
         cursor.execute(query)  
         rows = cursor.fetchall()
         return [SchoolClassModel(**dict(zip([column[0] for column in cursor.description], row))) for row in rows]
      except Exception as e:
         logger.error("Error occurred while listing classes: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def get_by_id(self, class_id) -> SchoolClassModel | None:
      try:
         cursor = self.connection.cursor()

         query = "SELECT * FROM SchoolClasses WHERE Id = ?"
         cursor.execute(query, (class_id,))  # Adjust the query as needed
         row = cursor.fetchone()
         if row:
            # The ** is Python's dictionary unpacking operator.
            return SchoolClassModel(**dict(zip([column[0] for column in cursor.description], row)))
         else:
            return None
      except Exception as e:
         logger.error("Error occurred while getting class by ID: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()

   #--------------------------------------------------------------------
   def create(self, school_class: SchoolClassModel) -> int:
      """
      Creates a new class and returns the new class's ID.

      :param school_class:
         (SchoolClassModel): The class data to insert.

      :return:
         int: The ID of the newly created class.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO SchoolClasses 
            (ClassName, Description, Instructor, StartDate, EndDate, Capacity, IsActive) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
         """
         cursor.execute(query,
            (school_class.ClassName, school_class.Description, school_class.Instructor, 
               school_class.StartDate, school_class.EndDate, 
               school_class.Capacity, school_class.IsActive)
         )
         row = cursor.fetchone()
         self.connection.commit()
         return cursor.lastrowid
      except Exception as e:
         logger.error("Error occurred while creating class: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()               

   #--------------------------------------------------------------------
   def create_batch(self, school_classes: list[SchoolClassModel]) -> list[int]:
      """
      Creates multiple classes in a batch and returns their IDs.

      :param school_classes:
         (list[SchoolClassModel]): The list of class data to insert.

      :return:
         list[int]: The IDs of the newly created classes.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO SchoolClasses 
            (ClassName, Description, Instructor, StartDate, EndDate, Capacity, IsActive) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
         """
         ids = []
         for school_class in school_classes:
            cursor.execute(query,
               (school_class.ClassName, school_class.Description, school_class.Instructor, 
                  school_class.StartDate, school_class.EndDate, 
                  school_class.Capacity, school_class.IsActive)
            )
            ids.append(cursor.lastrowid)
         self.connection.commit()
         return ids
      except Exception as e:
         logger.error("Error occurred while creating classes in batch: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()
   #--------------------------------------------------------------------
   def update(self, school_class: SchoolClassModel) -> int:
      """
      Updates an existing class.

      :param school_class:
         (SchoolClassModel): The class data to update.

      :return:
         int: The number of rows updated.
      """
      try:
         cursor = self.connection.cursor()
         query = """
            UPDATE SchoolClasses 
            SET ClassName = ?, Description = ?, Instructor = ?, StartDate = ?, EndDate = ?, Capacity = ?, IsActive = ?
            WHERE Id = ?
         """ 
         cursor.execute(
               query,
               (school_class.ClassName, school_class.Description, school_class.Instructor, school_class.StartDate, school_class.EndDate, school_class.Capacity, school_class.IsActive, school_class.Id)
         )
         self.connection.commit()
         return cursor.rowcount  # Returns the number of rows updated
      except Exception as e:
         logger.error("Error occurred while updating class: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def delete(self, id: int) -> int:
      """
      Deletes a class by its ID.

      :param id:
         id (int): The ID of the class to delete.

      :return:
         int: The number of rows deleted.
      """
      try:
         cursor = self.connection.cursor()

         query = "DELETE FROM SchoolClasses WHERE Id = ?"
         cursor.execute(query, (id,))
         self.connection.commit()
         logger.info(f"Deleted class with ID {id}, rows affected: {cursor.rowcount}")
         return cursor.rowcount  # Returns the number of rows deleted
      except Exception as e:
         logger.error("Error occurred while deleting class: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()