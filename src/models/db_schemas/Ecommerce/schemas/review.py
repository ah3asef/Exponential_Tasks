from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint


class Review(Base):
    __tablename__ = "reviews"
    
    __table_args__ =(
        CheckConstraint("rating BETWEEN 0 AND 5", name="check_rating_range"),
    )
    id = Column(Integer, primary_key=True,nullable=False,autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))

    rating = Column(Integer,nullable=False)
    comment = Column(Text,nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="reviews")
    product = relationship("Product", back_populates="reviews")
