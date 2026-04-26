from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.appointment import Appointment
from datetime import datetime

router = APIRouter(prefix="/appointments")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_appointment(doctor_id: int, patient_id: int, db: Session = Depends(get_db)):
    appointment = Appointment(
        doctor_id=doctor_id,
        patient_id=patient_id,
        appointment_date=datetime.now(),
        status="Scheduled"
    )
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment

@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return db.query(Appointment).all()
