import mysql.connector

def get_conexion():
    return mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'samuel84265',
        database = 'uteq_db',
        port=3307 
    )