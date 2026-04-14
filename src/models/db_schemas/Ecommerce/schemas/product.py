from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True,nullable=False)
    name = Column(String(200),nullable=False)
    description = Column(Text,nullable=False)
    price = Column(Float,nullable=False)
    stock = Column(Integer,nullable=False)

    category_id = Column(Integer, ForeignKey("categories.id"))

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    category = relationship("Category", back_populates="products")
    reviews = relationship("Review", back_populates="product",cascade="all, delete-orphan")
