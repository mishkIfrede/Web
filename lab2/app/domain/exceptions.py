# доменные исключения, не привязанные к HTTP-кодам

class DomainError(Exception):
    pass

class BookNotFoundError(DomainError):
    def __init__(self, book_id: int):
        super().__init__(f"Книга с ID={book_id} не найдена")

class StorageLimitExceededError(DomainError):
    def __init__(self, limit: int):
        super().__init__(f"Достигнут лимит хранилища: максимум {limit} книг")
