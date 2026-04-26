from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models.models as models
import schemas.schemas as schemas
from database import get_db

from routers import auth 

router = APIRouter(
    prefix="/advisors",
    tags=["Advisors"]
)

@router.post("/", response_model=schemas.AdvisorResponse, status_code=201)
def create_advisor(
    advisor: schemas.AdvisorCreate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user) 
):
    db_advisor = models.Advisor(**advisor.model_dump())
    db.add(db_advisor)
    db.commit()
    db.refresh(db_advisor)
    
    return db_advisor

@router.get("/", response_model=List[schemas.AdvisorWithFeedbacksResponse])
def get_advisors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    advisors = db.query(models.Advisor).offset(skip).limit(limit).all()
    return advisors

@router.put("/{advisor_id}", response_model=schemas.AdvisorResponse)
def update_advisor(
    advisor_id: int, 
    advisor: schemas.AdvisorCreate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_advisor = db.query(models.Advisor).filter(models.Advisor.id == advisor_id).first()
    if not db_advisor:
        raise HTTPException(status_code=404, detail="Beauty Advisor tidak ditemukan!")
    
    db_advisor.nama = advisor.nama
    db_advisor.brand = advisor.brand
    db_advisor.lokasi_store = advisor.lokasi_store
    
    db.commit()
    db.refresh(db_advisor)
    return db_advisor

@router.delete("/{advisor_id}", status_code=200)
def delete_advisor(
    advisor_id: int, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_advisor = db.query(models.Advisor).filter(models.Advisor.id == advisor_id).first()
    if not db_advisor:
        raise HTTPException(status_code=404, detail="Beauty Advisor tidak ditemukan!")
    
    db.delete(db_advisor)
    db.commit()
    return {"message": f"Beauty Advisor dengan ID {advisor_id} berhasil dihapus"}