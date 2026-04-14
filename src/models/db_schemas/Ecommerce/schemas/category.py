from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint



class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True,nullable=False,autoincrement=True)
    name = Column(String(200), unique=True,nullable=False)

    products = relationship("Product", back_populates="category")
