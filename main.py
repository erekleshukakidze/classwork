from typing import Optional

from sqlalchemy import Boolean, Integer, ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


DATABASE_URL = "postgresql+psycopg2://postgres:Ekeshu012@localhost:5432/library_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Reader(Base):
    __tablename__ = "readers"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    published_year: Mapped[int] = mapped_column(Integer, nullable=False)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    page_count: Mapped[int] = mapped_column(Integer, nullable=False, server_default="0")
    isbn: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    borrowed_by_id = mapped_column(
        Integer,
        ForeignKey("readers.id"),
        nullable=True,
    )



def add_book(
    title: str,
    author: str,
    published_year: int,
    page_count: int = 0,
    isbn: str = "",
) -> Book:
    with SessionLocal() as session:
        book = Book(
            title=title,
            author=author,
            published_year=published_year,
            is_available=True,
            page_count=page_count,
            isbn=isbn,
        )
        session.add(book)
        session.commit()
        session.refresh(book)
        return book


def list_books() -> list[Book]:
    with SessionLocal() as session:
        return session.query(Book).order_by(Book.id).all()


def set_availability(book_id: int, is_available: bool) -> bool:
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if book is None:
            return False
        book.is_available = is_available
        session.commit()
        return True


def delete_book(book_id: int) -> bool:
    with SessionLocal() as session:
        book = session.get(Book, book_id)
        if book is None:
            return False
        session.delete(book)
        session.commit()
        return True


if __name__ == "__main__":
    created = add_book("1984", "George Orwell", 1949, page_count=328, isbn="978-0451524935")
    print("Added:", created.id, created.title, created.is_available, created.isbn)

    for b in list_books():
        print(b.id, b.title, b.author, b.published_year, b.is_available, b.page_count, b.isbn)