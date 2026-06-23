import logging
from transformers import MarianMTModel, MarianTokenizer
from app.config import config

logger = logging.getLogger(__name__)

class TranslatorService:
    def __init__(self):
        self.model_name = config.HF_MODEL_NAME
        self.model = None
        self.tokenizer = None
        self._load_model()

    def _load_model(self):
        """Загрузка модели и токенизатора"""
        try:
            logger.info(f"Загрузка модели: {self.model_name}")
            self.tokenizer = MarianTokenizer.from_pretrained(self.model_name)
            self.model = MarianMTModel.from_pretrained(self.model_name)
            logger.info("Модель успешно загружена")
        except Exception as e:
            logger.error(f"Ошибка загрузки модели: {str(e)}")
            raise

    def translate(self, text: str) -> str:
        """Перевод текста"""
        if not self.model or not self.tokenizer:
            raise RuntimeError("Модель не загружена")

        try:
            # Токенизация и перевод
            inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
            translated = self.model.generate(**inputs)
            result = self.tokenizer.decode(translated[0], skip_special_tokens=True)
            logger.info(f"Перевод выполнен: '{text[:50]}...' -> '{result[:50]}...'")
            return result
        except Exception as e:
            logger.error(f"Ошибка перевода: {str(e)}")
            raise

# Создаем глобальный экземпляр
translator = TranslatorService()