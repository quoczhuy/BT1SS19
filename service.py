from sqlalchemy.orm import Session
from fastapi import HTTPException
from .models import Warehouse, Package, Waybill
from .schemas import WarehouseCreate, PackageUpdate

def create_warehouse(db: Session, warehouse_data: WarehouseCreate):
    try:
        # Giải nén dữ liệu bằng toán tử ** để tạo thực thể mới
        new_warehouse = Warehouse(**warehouse_data.model_dump())
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def get_warehouse_detail(db: Session, warehouse_id: int):
    # Thuộc tính packages của model_dump sẽ tự động được fetch thông qua ORM relationship
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return warehouse

def update_package(db: Session, package_id: int, package_data: PackageUpdate):
    package = db.query(Package).filter(Package.id == package_id).first()
    if not package:
        raise HTTPException(status_code=404, detail="Package not found")
    
    # Lấy ra các trường có được truyền (exclude_unset=True)
    update_data = package_data.model_dump(exclude_unset=True)
    if not update_data:
        return package

    try:
        # Cập nhật động theo dạng PATCH bằng cấu trúc lặp setattr
        for key, value in update_data.items():
            setattr(package, key, value)
            
        db.commit()
        db.refresh(package)
        return package
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def delete_waybill(db: Session, waybill_id: int):
    waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not waybill:
        raise HTTPException(status_code=404, detail="Waybill not found")
        
    try:
        # Hard Delete: Xóa vĩnh viễn khỏi DB
        db.delete(waybill)
        db.commit()
        return {"detail": "Waybill has been permanently deleted"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")