from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class Order(Base):
    __tablename__ = "orders"

    __table_args__ = (
        CheckConstraint("status IN ('PENDING' , 'COMPLETED' , 'CANCELLED')",name="checking_Pending_Status"),
    )

    id = Column(Integer, primary_key=True,nullable=False,autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    total = Column(Float,nullable=False)
    status = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="orders")
    order_products = relationship("OrderProduct", back_populates="order")
    payment = relationship("Payment", back_populates="order", uselist=False)
    shipping_address = relationship("ShippingAddress", back_populates="order", uselist=False)
