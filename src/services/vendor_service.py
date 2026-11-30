import logging
from factories.RepositoryFactory import RepositoryFactory
from models.vendor_model import VendorModel

logger = logging.getLogger(__name__)

class VendorService:
   def __init__(self, factory: RepositoryFactory):
      self.repo = factory.get_repository(VendorModel)

   def list_vendors(self) -> list[VendorModel]:
      return self.repo.get_all()
   
   def get_vendor(self, vendor_id: int) -> VendorModel | None:
      """Fetch a vendor by its ID."""
      return self.repo.get_by_id(vendor_id)
   
   def create(self, vendor: VendorModel) -> int:
      """Create a new vendor."""
      return self.repo.create(vendor)

   def create_batch(self, vendors: list[VendorModel]) -> list[int]:
      """Create multiple vendors in batch."""
      return self.repo.create_batch(vendors)
   
   def update(self, vendor: VendorModel) -> int:
      """Update an existing vendor."""
      return self.repo.update(vendor)
   
   def delete(self, vendor_id: int) -> int:
      """Delete a vendor by its ID."""
      return self.repo.delete(vendor_id)
