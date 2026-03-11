from sqlalchemy import Column, Integer, String, Boolean, Float
from database import Base

class Car(Base):
    __tablename__ = "cars"
    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, nullable=False) 
    model = Column(String, nullable=False) 
    year = Column(Integer, nullable=False) 
    price = Column(Float, nullable=False)
    available = Column(Boolean, default=True)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)