from pydantic import BaseModel, ConfigDict

class BookModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    pages: int
    is_available: bool


class BookListResponse(BaseModel):
    books: list[BookModel]