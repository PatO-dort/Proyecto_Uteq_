from app.models.user_model import get_conexion
from app.models.paquetes_model import PaqueteCreate, PaqueteUpdate

class PaquetesService:


    @staticmethod
    def get_by_user(user_id: int):
      conn = get_conexion()  # asegúrate de abrir la conexión
      cursor = conn.cursor(dictionary=True)
      cursor.execute("""
         SELECT * 
         FROM paquetes 
         WHERE ID_USUARIO_ASIGNADO = %s AND ENTREGADO = 0
       """, (user_id,))
      return cursor.fetchall()




    @staticmethod
    def get_by_id(paquete_id: int):
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM paquetes WHERE id = %s", (paquete_id,))
        return cursor.fetchone()

    @staticmethod
    def update(paquete_id: int, paquete: PaqueteUpdate):
        cursor = conn.cursor()
        fields = []
        values = []

        for key, value in paquete.dict(exclude_unset=True).items():
            fields.append(f"{key} = %s")
            values.append(value)

        values.append(paquete_id)

        sql = f"UPDATE paquetes SET {', '.join(fields)} WHERE id = %s"
        cursor.execute(sql, values)
        conn.commit()

        return cursor.rowcount
    
    
