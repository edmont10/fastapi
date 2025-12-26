from sqlalchemy import Column, String
from database import Base

class MovieModel(Base):
    __tablename__ = "usuarios"
    nombre_usuario = Column(String, index=True)
    contrasena = Column(String)