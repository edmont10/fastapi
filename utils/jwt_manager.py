
import jwt

def crear_token(data: dict):
    token: str = jwt.encode(payload=data, key="mi_clave", algorithm="HS256")
    return token

def validar_token(token: str) -> dict:
    # Si el token fue manipulado o la clave es incorrecta, lanzará un error
    data: dict = jwt.decode(token, key="mi_clave", algorithms=["HS256"])
    return data

