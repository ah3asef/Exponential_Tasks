from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class User(Base):
    __tablename__ = "users"
    
    __table_args__ =(
        CheckConstraint("role IN ('USER' , 'ADMIN')",name = 'checking_user_role'),
    )

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    name = Column(String)
    role = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    orders = relationship("Order", back_populates="user",cascade="all, delete-orphan")
    cart = relationship("Cart", back_populates="user", uselist=False,cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="user",cascade="all, delete-orphan")
    wishlist = relationship("Wishlist", back_populates="user", uselist=False,cascade="all, delete-orphan")
