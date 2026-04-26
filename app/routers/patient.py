from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.patient import Patient

router = APIRouter(prefix="/patients")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_patient(name: str, phone: str, db: Session = Depends(get_db)):
    patient = Patient(name=name, phone=phone)
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

@router.get("/")
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()
