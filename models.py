from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    #MANUAL ID
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    status = Column(String, default="planned")
    user_id = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
