from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel

app = FastAPI()


class BookModel(BaseModel):
    id: int
    title: str
    author: str
    pages: int
    is_available: bool


class BookListResponse(BaseModel):
    books: list[BookModel]


BOOKS = [
    BookModel(id=1, title="1984", author="George Orwell", pages=328, is_available=True),
    BookModel(id=2, title="Clean Code", author="Robert C. Martin", pages=464, is_available=True),
    BookModel(id=3, title="Dune", author="Frank Herbert", pages=688, is_available=False),
]


@app.get("/books", response_model=BookListResponse)
def get_books(available: bool | None = Query(default=None)):
    if available is None:
        return {"books": BOOKS}
    return {"books": [b for b in BOOKS if b.is_available == available]}


@app.get("/books/{book_id}", response_model=BookModel)
def get_book_details(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")