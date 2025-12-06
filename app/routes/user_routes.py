from fastapi import APIRouter
from pydantic import BaseModel
from app.services.user_service import create_user, login_user
from fastapi import APIRouter
from app.services.paquetes_service import PaquetesService


router = APIRouter()


class LoginRequest(BaseModel):
    correo: str
    cont: str

class RegisterRequest(BaseModel):
    nom: str
    correo: str
    cont: str

@router.post('/register')
def register(request: RegisterRequest):
    create_user(request.nom, request.correo, request.cont)
    return {'status': 'success', 'message': 'Usuario registrado correctamente'}

@router.post('/login')
def login(request: LoginRequest):
    user = login_user(request.correo, request.cont)
    if user:
        return {
            'status': 'success',
            'idUsuario': user['ID_USUARIOS'],
            'message': 'Accediste correctamente'
        }
    return {'status': 'error', 'message': 'Usuario o contraseña incorrectos'}

@router.get("/paquetes/asignados/{user_id}")
def get_paquetes_asignados(user_id: int):
    paquetes = PaquetesService.get_by_user(user_id)
    if paquetes:
        return {"status": "success", "paquetes": paquetes}
    return {"status": "error", "message": "No hay paquetes asignados"}