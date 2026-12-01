import logging
from factories.connection_factory import ConnectionFactory
from models.table_reset_model import TableResetModel

logger = logging.getLogger(__name__)

class TableResetService:
    def __init__(self):
        logger.info("Initializing TableResetService with connection.")
        connection = ConnectionFactory.get_connection()
        if connection is None:
            logger.error("Connection cannot be None.")
            raise ValueError("Connection cannot be None.")
        self.connection = connection

    def reset_table(self, model: TableResetModel):
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"DELETE FROM {model.TableName};")
            cursor.execute(f"DELETE FROM sqlite_sequence WHERE name = '{model.TableName}';")
            self.connection.commit()
        except Exception as e:
            logger.error(f"Error resetting table {model.TableName}: {e}")
            raise
        finally:
            cursor.close()