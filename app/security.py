import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.database import Usuario, get_db

SECRET = os.getenv("SECRET_KEY", "clave-de-desarrollo")


def crear_token(user_id):
    exp = datetime.now(timezone.utc) + timedelta(hours=1)
    return jwt.encode({"sub": str(user_id), "exp": exp}, SECRET, algorithm="HS256")


def usuario_actual(cred: HTTPAuthorizationCredentials = Depends(HTTPBearer()), db=Depends(get_db)):
    try:
        user_id = int(jwt.decode(cred.credentials, SECRET, algorithms=["HS256"])["sub"])
    except Exception:
        raise HTTPException(401, "Token inválido o expirado")
    usuario = db.get(Usuario, user_id)
    if not usuario:
        raise HTTPException(401, "Usuario no existe")
    return usuario


def password_correcta(password, hash_):
    return bcrypt.checkpw(password.encode(), hash_.encode())
