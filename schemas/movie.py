from pydantic import BaseModel,Field

#Esquemas para peliculas
class MovieBase(BaseModel):
    title: str = Field(default="Titulo de la pelicula", max_length=50, min_length=0)
    descripcion: str = Field(default="Descripción generica", max_length=50, min_length=0)
    año: int = Field(default=2025)
    rating: float = Field(ge=1, le=10) #Para valores de entre 1 a 5 estrellas
    categoria: str
    model_config = {
        "from_attributes": True
    } 

class Movie_create(MovieBase):
    pass

class Movie(MovieBase):
    id: int


