from fastapi import APIRouter, HTTPException,  Depends
from database import get_db
from models.movie import MovieModel
from sqlalchemy.orm import Session
from schemas.movie import Movie, Movie_create
from middlewares.jwt_bearer import JWTBearer


movie_router = APIRouter()

###--------------------METODOS CON BASES DE DATOS----------------------###

@movie_router.get("/moviesdatabase",tags=["Database"],response_model=list[Movie], dependencies=[Depends(JWTBearer())])
def obtener_movies_database(db: Session = Depends(get_db)):
    resultado = db.query(MovieModel).all()
    return resultado

@movie_router.get("/moviesdatabase/{id}",tags=["Database"],response_model=Movie)
def obtener_movie_database_id(id:int, db: Session = Depends(get_db)):
    query = db.query(MovieModel).filter(MovieModel.id==id)
    resultado = query.first()
    return resultado

@movie_router.get("/moviesdatabase/categoria/{categoria}",tags=["Database"],response_model=list[Movie])
def obtener_movies_database_by_category(categoria:str,db: Session = Depends(get_db)):
    query = db.query(MovieModel).filter(MovieModel.categoria==categoria)
    resultado = query.all()
    return resultado


@movie_router.post("/moviesdatabase",tags=["Database"],status_code=201)
def crear_movie_database(movie:Movie_create, db:Session = Depends(get_db)):
    nueva_pelicula = MovieModel(**movie.model_dump())

    db.add(nueva_pelicula)
    db.commit()
    db.refresh(nueva_pelicula)
    return nueva_pelicula

@movie_router.put("/moviesdatabase/{id}", tags=["Database"], response_model=Movie)
def actualizar_movie_database(id:int, movie:Movie_create, db:Session = Depends(get_db)):
    movie_seleccionada = db.query(MovieModel).filter(MovieModel.id == id ).first()
    print("si entro aqui")
    if not movie_seleccionada:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    #actualizamos la información
    movie_seleccionada.title = movie.title
    movie_seleccionada.descripcion = movie.descripcion
    movie_seleccionada.año = movie.año
    movie_seleccionada.rating = movie.rating
    movie_seleccionada.categoria = movie.categoria
    db.commit()
    db.refresh(movie_seleccionada)
    return movie_seleccionada


@movie_router.delete("/moviesdatabase/{id}", tags=["Database"], response_model=Movie )
def eliminar_movie_database(id:int, db:Session=Depends(get_db)):
    movie_eliminar = db.query(MovieModel).filter(MovieModel.id == id ).first()
    if not movie_eliminar:
        raise HTTPException(status_code=404, detail="Película no encontrada")
    db.delete(movie_eliminar)
    db.commit()
    return movie_eliminar












