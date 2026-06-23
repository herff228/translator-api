from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from app.routes import analyze, history
from app.db import engine, Base
from app.utils.logger import setup_logger
import logging

# Настройка логирования
setup_logger()
logger = logging.getLogger(__name__)

# Создание таблиц
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Translator API",
    description="API для перевода текста с Hugging Face",
    version="1.0.0"
)

# Настройка шаблонов
templates = Jinja2Templates(directory="app/templates")

# Главная страница (фронтенд)
@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Подключаем роуты
app.include_router(analyze.router, prefix="/api/v1", tags=["Translate"])
app.include_router(history.router, prefix="/api/v1", tags=["History"])

@app.on_event("startup")
async def startup_event():
    logger.info("=" * 50)
    logger.info("AI Translator API запущен!")
    logger.info("Открой браузер: http://localhost:8000")
    logger.info("=" * 50)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

# Обработчики ошибок
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    logger.error(f"HTTP ошибка: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    logger.error(f"Необработанная ошибка: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )