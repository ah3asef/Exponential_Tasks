from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
from sqlalchemy import CheckConstraint

class CartProduct(Base):
    __tablename__ = "cart_products"

    id = Column(Integer, primary_key=True,autoincrement=True,nullable=False)
    cart_id = Column(Integer, ForeignKey("carts.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer,nullable=False,default=1)

    cart = relationship("Cart", back_populates="cart_products")
    product = relationship("Product")
