from app.models.user_model import get_conexion
import bcrypt

def create_user(nom, correo, cont):
    conn = get_conexion()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO USUARIOS (NOMBRE, CORREO, PASSWORD) VALUES (%s, %s, %s)",
        (nom, correo, cont)
    )
    conn.commit()
    conn.close()

def login_user(correo, cont):
    conn = get_conexion()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT ID_USUARIOS, NOMBRE, CORREO FROM USUARIOS WHERE CORREO=%s AND PASSWORD=%s",
        (correo, cont)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"ID_USUARIOS": row[0], "NOMBRE": row[1], "CORREO": row[2]}
    return None
