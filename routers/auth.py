from fastapi import HTTPException, APIRouter
from schemas.usuario import Usuario
from utils.jwt_manager import crear_token


auth_router = APIRouter()


#-------------Autenticación------------------###
@auth_router.post("/login",tags=["Autenticacion"])
def login(user:Usuario):
    if user.nombre_usuario == "edwar@gmail.com" and user.contrasena=="edwar":
        token = crear_token(user.model_dump())
        return {"token":token}
    #si los datos son incorrectos
    raise HTTPException(status_code=401,detail="Credenciales invalidas")








