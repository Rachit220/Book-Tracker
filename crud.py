from sqlalchemy.orm import Session
from fastapi import HTTPException
from .models import Book

def get_books(db: Session):
    return db.query(Book).all()

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

    #Duplication not Allowed
def create_book(db: Session, book):
    if db.query(Book).filter(Book.id == book.id).first():
        raise HTTPException(status_code=400, detail="Book ID already exists")

    db_book = Book(
        id=book.id,
        title=book.title,
        author=book.author,
        status=book.status,
        user_id=book.user_id
    )

    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, data: dict):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return None

    for key, value in data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        return None

    db.delete(book)
    db.commit()
    return True