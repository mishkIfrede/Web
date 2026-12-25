# контроллер, преобразующий http-запросы в вызовы BookService, а доменные исключения — в http-статусы 400, 404

from fastapi import APIRouter, Depends, HTTPException, status
from app.application.services import BookService
from app.domain.exceptions import BookNotFoundError, StorageLimitExceededError
from app.presentation.schemas import BookIn, BookOut

router = APIRouter(prefix="/api/books", tags=["Books"])

def get_book_service() -> BookService:
    raise NotImplementedError("Зависимость должна быть переопределена в main.py")

@router.get("", response_model=list[BookOut], summary="Получить список всех книг")
def get_all_books(service: BookService = Depends(get_book_service)):
    return service.list_books()

@router.get(
    "/{book_id}",
    response_model=BookOut,
    summary="Получить детали книги по ID",
    responses={404: {"description": "Книга не найдена"}},
)
def get_book(book_id: int, service: BookService = Depends(get_book_service)):
    try:
        return service.get_book(book_id)
    except BookNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post(
    "",
    response_model=BookOut,
    status_code=status.HTTP_201_CREATED,
    summary="Добавить новую книгу",
    responses={400: {"description": "Достигнут лимит в 50 книг"}},
)
def create_book(book: BookIn, service: BookService = Depends(get_book_service)):
    try:
        return service.create_book(book.name, book.author, book.description)
    except StorageLimitExceededError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put(
    "/{book_id}",
    response_model=BookOut,
    summary="Обновить данные книги",
    responses={404: {"description": "Книга не найдена"}},
)
def update_book(book_id: int, book: BookIn, service: BookService = Depends(get_book_service)):
    try:
        return service.update_book(book_id, book.name, book.author, book.description)
    except BookNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить книгу",
    responses={404: {"description": "Книга не найдена"}},
)
def delete_book(book_id: int, service: BookService = Depends(get_book_service)):
    try:
        service.delete_book(book_id)
    except BookNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
