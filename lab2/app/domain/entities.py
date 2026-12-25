# основная сущность - книга

from dataclasses import dataclass

@dataclass
class Book:
    id: int | None
    name: str
    author: str
    description: str = ""