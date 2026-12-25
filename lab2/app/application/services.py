# сборник правил веб-приложения

from app.domain.entities import Book
from app.domain.exceptions import BookNotFoundError, StorageLimitExceededError
from app.domain.repository import BookRepository

class BookService:
    MAX_CAPACITY = 50

    def __init__(self, repository: BookRepository):
        self._repository = repository

    def list_books(self) -> list[Book]:
        return self._repository.get_all()

    def get_book(self, book_id: int) -> Book:
        book = self._repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(book_id)
        return book

    def create_book(self, name: str, author: str, description: str = "") -> Book:
        if self._repository.count() >= self.MAX_CAPACITY:
            raise StorageLimitExceededError(self.MAX_CAPACITY)
        book = Book(id=None, name=name, author=author, description=description)
        return self._repository.add(book)

    def update_book(self, book_id: int, name: str, author: str, description: str = "") -> Book:
        updated = self._repository.update(
            Book(id=book_id, name=name, author=author, description=description)
        )
        if updated is None:
            raise BookNotFoundError(book_id)
        return updated

    def delete_book(self, book_id: int) -> None:
        if not self._repository.delete(book_id):
            raise BookNotFoundError(book_id)
