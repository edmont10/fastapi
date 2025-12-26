
from sqlalchemy import Column, String, Float, Integer
from database import Base


class MovieModel(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    descripcion = Column(Integer)
    año = Column(Integer)
    rating = Column(Float)
    categoria  = Column(String)
