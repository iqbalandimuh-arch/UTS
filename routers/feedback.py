from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models.models as models
import schemas.schemas as schemas
from database import get_db

router = APIRouter(
    prefix="/feedbacks",
    tags=["Feedbacks"]
)

@router.post("/", response_model=schemas.FeedbackResponse, status_code=201)
def create_feedback(feedback: schemas.FeedbackCreate, db: Session = Depends(get_db)):
    cek_advisor = db.query(models.Advisor).filter(models.Advisor.id == feedback.advisor_id).first()
    if not cek_advisor:
        raise HTTPException(status_code=404, detail="Beauty Advisor tidak ditemukan!")

    db_feedback = models.Feedback(**feedback.model_dump())
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    
    return db_feedback

@router.get("/", response_model=List[schemas.FeedbackResponse])
def get_feedbacks(db: Session = Depends(get_db)):
    return db.query(models.Feedback).all()

@router.get("/search", response_model=List[schemas.FeedbackResponse])
def search_feedbacks(
    advisor_id: int = None, 
    advisor_name: str = None, 
    db: Session = Depends(get_db)
):
    query = db.query(models.Feedback).join(models.Advisor)

    if advisor_id:
        query = query.filter(models.Feedback.advisor_id == advisor_id)
    
    if advisor_name:
        query = query.filter(models.Advisor.nama.ilike(f"%{advisor_name}%"))

    hasil = query.all()
    
    if not hasil:
        raise HTTPException(status_code=404, detail="Feedback tidak ditemukan untuk pencarian tersebut")
        
    return hasil