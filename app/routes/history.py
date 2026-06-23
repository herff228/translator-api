from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import RequestHistory
from app.schemas import HistoryResponse
from typing import List

router = APIRouter()

@router.get("/history", response_model=List[HistoryResponse])
async def get_history(db: Session = Depends(get_db)):
    """Получение последних 20 запросов"""
    try:
        entries = db.query(RequestHistory).order_by(
            RequestHistory.created_at.desc()
        ).limit(20).all()
        return entries
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@router.get("/history/{history_id}", response_model=HistoryResponse)
async def get_history_by_id(history_id: int, db: Session = Depends(get_db)):
    """Получение конкретного запроса по ID"""
    try:
        entry = db.query(RequestHistory).filter(RequestHistory.id == history_id).first()
        if not entry:
            raise HTTPException(status_code=404, detail="Request not found")
        return entry
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")