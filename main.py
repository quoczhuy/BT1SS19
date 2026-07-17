from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from . import database, models, schemas, service
from .database import get_db

# Tạo bảng trong database (Nếu chưa dùng Alembic)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Logistics API", version="1.0.0")

@app.post("/warehouses", response_model=schemas.WarehouseDetailResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse_in: schemas.WarehouseCreate, db: Session = Depends(get_db)):
    """API Tạo mới Nhà kho"""
    return service.create_warehouse(db=db, warehouse_data=warehouse_in)

@app.get("/warehouses/{warehouse_id}", response_model=schemas.WarehouseDetailResponse, status_code=status.HTTP_200_OK)
def get_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    """API Lấy chi tiết Nhà kho (Lồng ghép danh sách Kiện hàng)"""
    return service.get_warehouse_detail(db=db, warehouse_id=warehouse_id)

@app.patch("/packages/{package_id}", response_model=schemas.PackageResponse, status_code=status.HTTP_200_OK)
def update_package(package_id: int, package_in: schemas.PackageUpdate, db: Session = Depends(get_db)):
    """API Cập nhật động thông tin Kiện hàng"""
    return service.update_package(db=db, package_id=package_id, package_data=package_in)

@app.delete("/waybills/{waybill_id}", status_code=status.HTTP_200_OK)
def delete_waybill(waybill_id: int, db: Session = Depends(get_db)):
    """API Xóa vĩnh viễn Vận đơn"""
    return service.delete_waybill(db=db, waybill_id=waybill_id)