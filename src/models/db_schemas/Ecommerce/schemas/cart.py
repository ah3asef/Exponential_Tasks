from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True,nullable=False,autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="cart")
    cart_products = relationship("CartProduct", back_populates="cart")
