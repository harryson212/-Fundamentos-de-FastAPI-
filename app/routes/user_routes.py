from fastapi import APIRouter, HTTPException, Response
from app.schemas.user_schema import User, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

users = []


# POST - crear usuario
@router.post("/", response_model=UserResponse)
def create_user(user: User, response: Response):

    # headers personalizados (AQUÍ SÍ FUNCIONA)
    response.headers["X-App-Name"] = "device_systems"
    response.headers["X-API-Version"] = "1.0"

    # evitar duplicados
    for u in users:
        if u.email == user.email:
            raise HTTPException(status_code=400, detail="Email ya existe")

    users.append(user)
    return user


# GET todos (con filtros)
@router.get("/", response_model=list[UserResponse])
def get_users(role: str = None, is_active: bool = None):

    result = users

    if role:
        result = [u for u in result if u.role == role]

    if is_active is not None:
        result = [u for u in result if u.is_active == is_active]

    return result


# GET por ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):

    for u in users:
        if u.id == user_id:
            return u

    raise HTTPException(status_code=404, detail="Usuario no encontrado")