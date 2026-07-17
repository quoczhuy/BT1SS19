from pydantic import BaseModel, ConfigDict
from typing import List, Optional

# --- PACKAGE SCHEMAS ---
class PackageResponse(BaseModel):
    id: int
    package_code: str
    weight: float
    warehouse_id: int
    
    model_config = ConfigDict(from_attributes=True)

class PackageUpdate(BaseModel):
    # Các trường có thể truyền hoặc không khi update bằng PATCH
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None

# --- WAREHOUSE SCHEMAS ---
class WarehouseCreate(BaseModel):
    warehouse_name: str
    location: str

class WarehouseDetailResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    # Lồng ghép danh sách kiện hàng liên kết (1-N)
    packages: List[PackageResponse] = []

    model_config = ConfigDict(from_attributes=True)

# --- WAYBILL SCHEMAS ---
class WaybillResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str
    package_id: int

    model_config = ConfigDict(from_attributes=True)