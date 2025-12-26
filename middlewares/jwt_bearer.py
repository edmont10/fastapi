
from fastapi import HTTPException, Request
from fastapi.security import HTTPBearer
from utils.jwt_manager import validar_token


class JWTBearer(HTTPBearer):
    async def __call__(self, request: Request):
        auth = await super().__call__(request)
        # Aquí llamarías a tu función:
        data = validar_token(auth.credentials)
        if data['nombre_usuario'] != "edwar@gmail.com" and data["contrasena"] != "edwar":
             raise HTTPException(status_code=403, detail="No autorizado")