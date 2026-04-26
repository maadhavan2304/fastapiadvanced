from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.doctor import Doctor

router = APIRouter(prefix="/doctors")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_doctor(name: str, specialization: str, db: Session = Depends(get_db)):
    doctor = Doctor(name=name, specialization=specialization)
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor

@router.get("/")
def get_doctors(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(Doctor).offset(skip).limit(limit).all()

@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).get(doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    db.delete(doctor)
    db.commit()
    return {"message": "Deleted"}
