# модели передачи данных для валидации http-запросов и генерации документации swagger

from pydantic import BaseModel, Field

class BookIn(BaseModel):
    name: str = Field(..., min_length=1, example="Мастер и Маргарита", description="Название книги")
    author: str = Field(..., min_length=1, example="Михаил Булгаков", description="Автор книги")
    description: str = Field(default="", example="Роман о визите дьявола в Москву.", description="Описание книги")

class BookOut(BookIn):
    id: int = Field(..., example=1, description="Уникальный идентификатор")

    class Config:
        from_attributes = True
