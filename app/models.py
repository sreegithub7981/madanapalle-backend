from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    password = Column(String)

class Product(Base):

    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer) 
    image_url = Column(String)
    shop_name = Column(String)

class Shop(Base):
    __tablename__ = "shops"
    id = Column(Integer, primary_key=True)
    shop_name = Column(String)
    owner_name = Column(String)


class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    customer_name = Column(String)
    customer_phone = Column(String)
    product_name = Column(String)
    shop_name = Column(String)
    owner_name = Column(String)
    quantity = Column(Integer)
    status = Column(String, default="Pending")








