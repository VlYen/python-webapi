import logging
from models.vendor_model import VendorModel

logger = logging.getLogger(__name__)

class SqlLiteVendorsRepository:
   def __init__(self, connection):
      logger.info("Initializing SqlLiteVendorsRepository with provided connection.")
      if connection is None:
         logger.error("Connection cannot be None.")
         raise ValueError("Connection cannot be None.")
      self.connection = connection

   #--------------------------------------------------------------------
   def get_all(self) -> list[VendorModel]:
      cursor = None
      try:
         query = "SELECT * FROM Vendors"

         cursor = self.connection.cursor()
         cursor.execute(query)  
         rows = cursor.fetchall()
         return [VendorModel(**dict(zip([column[0] for column in cursor.description], row))) for row in rows]
      except Exception as e:
         logger.error("Error occurred while listing vendors: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def get_by_id(self, vendor_id) -> VendorModel | None:
      cursor = None
      try:
         cursor = self.connection.cursor()

         query = "SELECT * FROM Vendors WHERE VendorID = ?"
         cursor.execute(query, (vendor_id,))  # Adjust the query as needed
         row = cursor.fetchone()
         if row:
            # The ** is Python's dictionary unpacking operator.
            return VendorModel(**dict(zip([column[0] for column in cursor.description], row)))
         else:
            return None
      except Exception as e:
         logger.error("Error occurred while getting vendor by ID: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()

   #--------------------------------------------------------------------
   def create(self, vendor: VendorModel) -> int:
      """
      Creates a new vendor and returns the new vendor's ID.

      :param vendor:
         (VendorModel): The vendor data to insert.

      :return:
         int: The ID of the newly created vendor.
      """
      cursor = None
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO Vendors 
            (VendorName, VendorPhone, Email) 
            VALUES (?, ?, ?)
         """
         cursor.execute(query, (vendor.VendorName, vendor.VendorPhone, vendor.Email))
         self.connection.commit()
         return cursor.lastrowid
      except Exception as e:
         logger.error("Error occurred while creating vendor: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()               

   #--------------------------------------------------------------------
   def create_batch(self, vendors: list[VendorModel]) -> list[int]:
      """
      Creates multiple vendors in a batch and returns their IDs.

      :param vendors:
         (list[VendorModel]): The list of vendor data to insert.

      :return:
         list[int]: The IDs of the newly created vendors.
      """
      cursor = None
      try:
         cursor = self.connection.cursor()
         query = """
            INSERT INTO Vendors 
            (VendorName, VendorPhone, Email) 
            VALUES (?, ?, ?)
         """
         ids = []
         for vendor in vendors:
            cursor.execute(query, (vendor.VendorName, vendor.VendorPhone, vendor.Email))
            ids.append(cursor.lastrowid)
         self.connection.commit()
         return ids
      except Exception as e:
         logger.error("Error occurred while creating vendors in batch: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()
   #--------------------------------------------------------------------
   def update(self, vendor: VendorModel) -> int:
      """
      Updates an existing vendor.

      :param vendor:
         (VendorModel): The vendor data to update.

      :return:
         int: The number of rows updated.
      """
      cursor = None
      try:
         cursor = self.connection.cursor()
         query = """
            UPDATE Vendors 
            SET VendorName = ?, VendorPhone = ?, Email = ?
            WHERE VendorID = ?
         """ 
         cursor.execute(
               query,
               (vendor.VendorName, vendor.VendorPhone, vendor.Email, vendor.VendorID)
         )
         self.connection.commit()
         return cursor.rowcount  # Returns the number of rows updated
      except Exception as e:
         logger.error("Error occurred while updating vendor: %s", e)
         raise e
      finally:
         if cursor:
            cursor.close()

   #--------------------------------------------------------------------
   def delete(self, id: int) -> int:
      """
      Deletes a vendor by its ID.

      :param id:
         id (int): The ID of the vendor to delete.

      :return:
         int: The number of rows deleted.
      """
      cursor = None
      try:
         cursor = self.connection.cursor()

         query = "DELETE FROM Vendors WHERE VendorID = ?"
         cursor.execute(query, (id,))
         self.connection.commit()
         logger.info(f"Deleted vendor with ID {id}, rows affected: {cursor.rowcount}")
         return cursor.rowcount  # Returns the number of rows deleted
      except Exception as e:
         logger.error("Error occurred while deleting vendor: %s", e)
         raise e
      finally:
         if cursor:
               cursor.close()