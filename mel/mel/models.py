from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import (
    Mapped,
    mapped_as_dataclass,
    mapped_column,
    registry,
    relationship,
)

table_registry = registry()


@mapped_as_dataclass(table_registry)
class User:
    __tablename__ = 'user_account'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    username: Mapped[str] = mapped_column(String(30), unique=True)
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]


@mapped_as_dataclass(table_registry)
class Writer:
    __tablename__ = 'writers'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    name: Mapped[str] = mapped_column(String(40), unique=True)
    books: Mapped[list['Book']] = relationship(
        init=False, back_populates='writer', cascade='all, delete-orphan'
    )


@mapped_as_dataclass(table_registry)
class Book:
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    year: Mapped[int]
    title: Mapped[str] = mapped_column(unique=True)
    id_writer: Mapped[int] = mapped_column(ForeignKey('writers.id'))
    writer: Mapped[Writer] = relationship(init=False, back_populates='books')
