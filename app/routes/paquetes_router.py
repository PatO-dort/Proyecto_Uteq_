from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.models.user_model import get_conexion

router = APIRouter(prefix="/paquetes", tags=["Paquetes"])

# Endpoint para subir foto y ubicación del paquete
@router.post("/subir_foto")
async def subir_foto(
    ID_PAQUETE: int = Form(...),
    LAT: float = Form(...),
    LNG: float = Form(...),
    ENTREGADO: int = Form(...),
    EVIDENCIA_FOTO: UploadFile = File(...)
):
    try:
        conn = get_conexion()
        cursor = conn.cursor()
        foto_bytes = await EVIDENCIA_FOTO.read()
        sql = """
        UPDATE paquetes
        SET LAT=%s, LNG=%s, ENTREGADO=%s, EVIDENCIA_FOTO=%s
        WHERE ID_PAQUETE=%s
        """
        cursor.execute(sql, (LAT, LNG, ENTREGADO, foto_bytes, ID_PAQUETE))
        conn.commit()
        cursor.close()
        conn.close()

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Paquete no encontrado")

        return {"status": "success", "message": "Paquete actualizado correctamente"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {e}")



@router.get("/asignados/{id_usuario}")
def listar_paquetes_asignados(id_usuario: int):
    conn = get_conexion()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.ID_PAQUETE, p.DESCRIPCION, p.DIRECCION, p.ENTREGADO,
               p.LAT, p.LNG, u.NOMBRE AS USUARIO_ASIGNADO
        FROM PAQUETES p
        LEFT JOIN USUARIOS u ON p.ID_USUARIO_ASIGNADO = u.ID_USUARIOS
        WHERE p.ID_USUARIO_ASIGNADO = %s
    """, (id_usuario,))
    paquetes = cursor.fetchall()
    conn.close()
    return paquetes
