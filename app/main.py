from fastapi import Depends, FastAPI, HTTPException

from app.database import Usuario, get_db
from app.schemas import Login, Matrices
from app.security import crear_token, password_correcta, usuario_actual

app = FastAPI(title="API Multiplicación de Matrices")
@app.get("/", include_in_schema=False)
def inicio():
    return {"mensaje": "API de matrices funcionando", "docs": "/docs"}

@app.post("/login")
def login(datos: Login, db=Depends(get_db)):
    u = db.query(Usuario).filter_by(username=datos.username).first()
    if not u or not password_correcta(datos.password, u.password_hash):
        raise HTTPException(401, "Usuario o contraseña incorrectos")
    return {"access_token": crear_token(u.id), "token_type": "bearer"}


@app.post("/multiplica")
def multiplica(m: Matrices, _=Depends(usuario_actual)):
    return {"resultado": [[sum(x * y for x, y in zip(f, c)) for c in zip(*m.b)] for f in m.a]}


@app.get("/credenciales")
def credenciales(u=Depends(usuario_actual)):
    return {"id": u.id, "username": u.username}
