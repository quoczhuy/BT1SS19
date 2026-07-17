from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    # Quan hệ 1-N: 1 Nhà kho có nhiều kiện hàng
    packages = relationship("Package", back_populates="warehouse")

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_code = Column(String(100), unique=True, nullable=False, index=True)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))

    # Quan hệ N-1 với Warehouse
    warehouse = relationship("Warehouse", back_populates="packages")
    
    # Quan hệ 1-1 với Waybill, uselist=False ép kiểu trả về là một đối tượng (không phải list)
    waybill = relationship("Waybill", back_populates="package", uselist=False)

class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(100), unique=True, nullable=False, index=True)
    shipping_status = Column(String(100), nullable=False)
    
    # Khóa ngoại duy nhất (unique=True) đảm bảo tính độc bản của vận đơn với kiện hàng
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True)

    # Quan hệ 1-1 ngược lại với Package
    package = relationship("Package", back_populates="waybill")