from pydantic import BaseModel

#Esquemas para usuarios
class Usuario(BaseModel):
    nombre_usuario: str
    contrasena: str