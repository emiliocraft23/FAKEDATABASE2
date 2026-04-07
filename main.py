from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel

# 1. Definición del modelo usando SQLModel
class User(SQLModel):
    username: str
    password: str

# 2. Base de datos "quemada" en código (hardcoded)
db_users = [
    User(username="admin", password="admin"),
    User(username="user", password="user"),
    User(username="guest", password="guest"),
    User(username="john", password="chocolate14")
]

# 3. Inicialización de la API
app = FastAPI(
    title="API de Autenticación Básica",
    description="API REST mínima con FastAPI para simular un login.",
    version="1.0.0"
)

@app.get("/", tags=["General"])
def read_root():
    """Endpoint raíz para comprobar que la API está funcionando."""
    return {"mensaje": "API de login activa. Ve a /docs para probarla."}

@app.post("/login", tags=["Autenticación"])
def login(user: User):
    """
    Endpoint para validar credenciales.
    Compara el usuario y contraseña enviados contra la base de datos embebida.
    """
    for db_user in db_users:
        if db_user.username == user.username and db_user.password == user.password:
            return {"status": "success", "message": "Login exitoso", "username": user.username}
    
    # Si no se encuentra coincidencia, se lanza error 401
    raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")