from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.ml_service import translator
from app.db import get_db
from app.models import RequestHistory
from app.config import config
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_text(request: AnalyzeRequest, db: Session = Depends(get_db)):
    """
    Обработка текста: перевод с помощью Hugging Face модели
    """
    # Валидация пустого текста
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    # Ограничение длины
    if len(request.text) > config.MAX_TEXT_LENGTH:
        raise HTTPException(
            status_code=400,
            detail=f"Text too long. Maximum {config.MAX_TEXT_LENGTH} characters"
        )

    try:
        # Перевод
        translated_text = translator.translate(request.text)

        # Сохранение в БД
        history_entry = RequestHistory(
            input_text=request.text,
            result_text=translated_text,
            model_name=translator.model_name
        )
        db.add(history_entry)
        db.commit()
        db.refresh(history_entry)

        logger.info(f"Запрос сохранен с ID: {history_entry.id}")

        return AnalyzeResponse(
            result=translated_text,
            model=translator.model_name
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Ошибка при обработке запроса: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")