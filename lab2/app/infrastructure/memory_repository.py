# реализация хранилища в памяти

from app.domain.entities import Book
from app.domain.repository import BookRepository

class InMemoryBookRepository(BookRepository):
    def __init__(self):
        self._storage: dict[int, Book] = {
            1: Book(1, "Преступление и наказание", "Фёдор Достоевский", "Социально-психологический и социально-философский роман."),
            2: Book(2, "1984", "Джордж Оруэлл", "Роман-антиутопия о тоталитарном обществе."),
        }
        self._next_id = 3

    def get_all(self) -> list[Book]:
        return list(self._storage.values())

    def get_by_id(self, book_id: int) -> Book | None:
        return self._storage.get(book_id)

    def add(self, book: Book) -> Book:
        saved = Book(
            id=self._next_id,
            name=book.name,
            author=book.author,
            description=book.description,
        )
        self._storage[self._next_id] = saved
        self._next_id += 1
        return saved

    def update(self, book: Book) -> Book | None:
        if book.id is None or book.id not in self._storage:
            return None
        self._storage[book.id] = book
        return book

    def delete(self, book_id: int) -> bool:
        if book_id not in self._storage:
            return False
        del self._storage[book_id]
        return True

    def count(self) -> int:
        return len(self._storage)
