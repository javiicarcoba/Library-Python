from dotenv import load_dotenv
import mysql.connector
import os

load_dotenv()

def get_connection():
    user = os.environ.get('MYSQL_USERNAME')
    password = os.environ.get('MYSQL_PASSWORD')
    server = os.environ.get('MYSQL_SERVER')
    database = os.environ.get('MYSQL_DATABASE')

    if user is None or password is None or server is None or database is None:
        raise Exception("No se han cargado correctamente los datos para la conexion a la base de datos")
    
    conn = mysql.connector.connect(host=server, database=database, user=user, password=password)

    return conn

class Database:
    def __init__(self):
        self._conn = None

    def __enter__(self):
        self._conn = get_connection()
        return self

    def __exit__(self, exc_type, exc, tb):
        if self._conn is None:
            return
        
        try:
            if exc_type is None:
                print("commit")
                self._conn.commit()
            else:
                print("rollback")
                self._conn.rollback()
        finally:
            print("cierro")
            self._conn.close()

    def execute_query(self, sql, params=()):
        if self._conn is None:
            raise RuntimeError("Usa Database dentro de un with")

        cursor = self._conn.cursor(dictionary=True)
        try:
            cursor.execute(sql, params)
            return cursor.fetchall()
        finally:
            cursor.close()

    def execute_non_query(self, sql, params=()):
        if self._conn is None:
            raise RuntimeError("Usa Database dentro de un with")

        cursor = self._conn.cursor()
        try:
            cursor.execute(sql, params)
            return cursor.lastrowid

        finally:
            cursor.close()