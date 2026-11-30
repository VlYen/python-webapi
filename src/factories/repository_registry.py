from functools import lru_cache

from factories.RepositoryFactory import RepositoryFactory
from factories.connection_factory import ConnectionFactory
from repositories.SqlLiteCoursesRepository import SqlLiteCoursesRepository
from repositories.SqlLiteStudentRepository import SqlLiteStudentRepository
from repositories.SqlLiteVendorsRepository import SqlLiteVendorsRepository
from models.course_model import CourseModel
from models.student_model import StudentModel
from models.vendor_model import VendorModel


@lru_cache
def get_repository_factory() -> RepositoryFactory:
    """Provides a cached instance of RepositoryFactory with registered repositories."""
    factory = RepositoryFactory()
    factory.register(
        CourseModel,
        lambda: SqlLiteCoursesRepository(ConnectionFactory.get_connection())
    )
    factory.register(
        StudentModel,
        lambda: SqlLiteStudentRepository(ConnectionFactory.get_connection())
    )
    factory.register(
        VendorModel,
        lambda: SqlLiteVendorsRepository(ConnectionFactory.get_connection())
    )
    return factory