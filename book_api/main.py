from fastapi import FastAPI, HTTPException
from typing import List
from models import Book

app = FastAPI(title="Book API", version="1.0")

# In-memory "database"
books_db: List[Book] = []

@app.get("/")
def home():
    return {"message": "Welcome to Book API"}

@app.post("/books", response_model=Book)
def create_book(book: Book):
    if any(b.id == book.id for b in books_db):
        raise HTTPException(status_code=400, detail="Book ID already exists")
    books_db.append(book)
    return book

@app.get("/books", response_model=List[Book])
def read_books():
    return books_db

@app.get("/books/{book_id}", response_model=Book)
def read_book(book_id: int):
    book = next((b for b in books_db if b.id == book_id), None)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    global books_db
    if not any(b.id == book_id for b in books_db):
        raise HTTPException(status_code=404, detail="Book not found")
    books_db = [b for b in books_db if b.id != book_id]
    return {"message": "Book deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
