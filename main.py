from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import Base
from . import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book Tracker API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/books")
def list_books(db: Session = Depends(get_db)):
    return crud.get_books(db)

@app.post("/books", status_code=201)
def add_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)

@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(404, "Book not found")
    return book

@app.put("/books/{book_id}")
def update_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    updated = crud.update_book(db, book_id, book.dict())
    if not updated:
        raise HTTPException(404, "Book not found")
    return updated

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_book(db, book_id)
    if not deleted:
        raise HTTPException(404, "Book not found")
    return {"message": "Book deleted"}

@app.get("/users/{user_id}/books")
def user_books(user_id: int, db: Session = Depends(get_db)):
    return db.query(crud.Book).filter(crud.Book.user_id == user_id).all()