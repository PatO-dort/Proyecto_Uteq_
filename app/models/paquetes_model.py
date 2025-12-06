from pydantic import BaseModel
from datetime import date

class PaqueteBase(BaseModel):
    nombre: str
    descripcion: str | None = None
    precio: float
    fecha_inicio: date
    fecha_fin: date
    estado: bool = True

class PaqueteCreate(PaqueteBase):
    pass

class PaqueteUpdate(BaseModel):
    nombre: str | None = None
    descripcion: str | None = None
    precio: float | None = None
    fecha_inicio: date | None = None
    fecha_fin: date | None = None
    estado: bool | None = None

class Paquete(PaqueteBase):
    id: int

    class Config:
        orm_mode = True
