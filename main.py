
from fastapi import FastAPI
from database import Base,engine
from routers.movie import movie_router
from routers.auth import auth_router

app = FastAPI(
    title= "Mi primera API",
    description= "Esta es mi primera API con FastAPI, Pydantic y SQLAlchemy",
    version= "2.0"
)

#Creacion de tablas
Base.metadata.create_all(bind=engine)

#inclusión de router
app.include_router(movie_router)
app.include_router(auth_router)


#Inicio
@app.get("/", tags=["Home"])
def home():
    return {"message": "Bienvenido a mi API modularizada"}














