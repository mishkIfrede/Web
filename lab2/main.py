# "точка сборки" проекта

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.application.services import BookService
from app.infrastructure.memory_repository import InMemoryBookRepository
from app.presentation.routes import get_book_service, router

app = FastAPI(
    title="Library REST API + Onion Architecture",
    description="CRUD-сервис библиотеки в памяти с лимитом в 50 книг на луковой архитектуре",
    version="1.0.0",
)

# инициализация зависимостей
repository = InMemoryBookRepository()
book_service = BookService(repository=repository)

app.dependency_overrides[get_book_service] = lambda: book_service
app.include_router(router)

app.mount("/", StaticFiles(directory="static", html=True), name="static")
