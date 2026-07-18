from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import models
import schemas

def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate):
    try:
        db_warehouse = models.Warehouse(**warehouse.model_dump())
        db.add(db_warehouse)
        db.commit()
        db.refresh(db_warehouse)
        return db_warehouse
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Lỗi hệ thống khi tạo nhà kho: {str(e)}"
        )

def get_warehouse(db: Session, warehouse_id: int):
    db_warehouse = db.query(models.Warehouse).filter(models.Warehouse.id == warehouse_id).first()
    if not db_warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy nhà kho"
        )
    return db_warehouse

def update_package(db: Session, package_id: int, package_update: schemas.PackageUpdate):
    db_package = db.query(models.Package).filter(models.Package.id == package_id).first()
    if not db_package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy kiện hàng"
        )
    
    update_data = package_update.model_dump(exclude_unset=True)
    
    try:
        for key, value in update_data.items():
            setattr(db_package, key, value)
            
        db.commit()
        db.refresh(db_package)
        return db_package
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Lỗi hệ thống khi cập nhật kiện hàng: {str(e)}"
        )

def delete_waybill(db: Session, waybill_id: int):
    db_waybill = db.query(models.Waybill).filter(models.Waybill.id == waybill_id).first()
    if not db_waybill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Không tìm thấy vận đơn"
        )
    
    try:
        db.delete(db_waybill)
        db.commit()
        return {"message": "Đã xóa vĩnh viễn vận đơn thành công"}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Lỗi hệ thống khi xóa vận đơn: {str(e)}"
        )