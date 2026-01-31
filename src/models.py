from pydantic import BaseModel, field_validator
import re

class Book(BaseModel):
    title: str
    price: float
    availability: int
    url: str
    image_url: str

    # Валидатор для цены: ищем поле 'price'
    @field_validator('price', mode='before')
    def clean_price(cls, v):
        if isinstance(v, str):
            # Оставляем только цифры и точку
            cleaned = re.sub(r'[^\d.]', '', v)
            return float(cleaned)
        return v

    # Валидатор для наличия: ищем поле 'availability'
    @field_validator('availability', mode='before')
    def clean_availability(cls, v):
        if isinstance(v, str):
            # Вытаскиваем только цифры из текста
            match = re.search(r'\d+', v)
            if match:
                return int(match.group())
        return 0