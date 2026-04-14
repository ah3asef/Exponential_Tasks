from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class OrderProduct(Base):
    __tablename__ = "order_products"

    id = Column(Integer, primary_key=True,nullable=False,autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer,nullable=False,default=1)

    order = relationship("Order", back_populates="order_products")
    product = relationship("Product")