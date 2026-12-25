# абстрактный интерфейс хранилища

from abc import ABC, abstractmethod # Abstract Base Classes
from app.domain.entities import Book

class BookRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Book]:
        pass

    @abstractmethod
    def get_by_id(self, book_id: int) -> Book | None:
        pass

    @abstractmethod
    def add(self, book: Book) -> Book:
        pass

    @abstractmethod
    def update(self, book: Book) -> Book | None:
        pass

    @abstractmethod
    def delete(self, book_id: int) -> bool:
        pass

    @abstractmethod
    def count(self) -> int:
        pass
