from fastapi import FastAPI, Path, Query, HTTPException
from Books import Book, BookRequest
from starlette import status

app = FastAPI()

BOOKS = [
    Book(1, "Computer Science Pro", "David Lopez", "Amazing book", 5, published_date=2012),
    Book(2, "Be fast with Fast API", "David Lopez", "A great book", 5, published_date=2020),
    Book(3, "Master Endpoints", "Author 1", "An awesome book", 5, published_date=2024),
    Book(4, "HP1", "Author 2", "Book description", 3, published_date=2015),
    Book(5, "HP2", "Author 3", "Book description", 2, published_date=1998),
    Book(6, "HP3", "Author 4", "Book description", 1, published_date=2001)
]

@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book

    raise HTTPException(status_code=404, detail="Book not found")

@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS
async def read_book_by_rating(rating: int, published_date: int = Query(gt=-1, lt=6)):
    books_to_return = []

    for book in BOOKS:
        if book.rating == rating and book.published_date == published_date:
            books_to_return.append(book)

    return books_to_return

@app.get("/books/published/", status_code=status.HTTP_200_OK)
async def read_book_by_published_date(published_date: int = Query(gt=0)):
    books_to_return = []

    for book in BOOKS:
        if book.published_date == published_date:
            books_to_return.append(book)

    return books_to_return

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book


@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    booksToReturn = []

    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() \
            and book.get('category').casefold() == category.casefold():
            booksToReturn.append(book)

    return booksToReturn

@app.post("/books/create_book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))

@app.put("/books/update_book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    book_changed = False

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            book_changed = True

    if not book_changed:
        raise HTTPException(status_code=404, detail="Book not found")

@app.delete("/books/delete_book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_changed = False

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            book_changed = True
            break

    if not book_changed:
        raise HTTPException(status_code=404, detail="Book not found")

def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book