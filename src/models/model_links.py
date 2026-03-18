import secrets
import string
from datetime import datetime
from src.config.mysql_connection import get_mysql_connection


class Link:

    @staticmethod
    def leer_links():
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM links ORDER BY created_at DESC')
            datos = cursor.fetchall()
        conn.close()
        return datos

    @staticmethod
    def obtener_por_id(link_id):
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM links WHERE id = %s', (link_id,))
            dato = cursor.fetchone()
        conn.close()
        return dato

    @staticmethod
    def obtener_por_codigo(short_code):
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute('SELECT * FROM links WHERE short_code = %s', (short_code,))
            dato = cursor.fetchone()
        conn.close()
        return dato

    @staticmethod
    def existe_url(original_url):
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute('SELECT id FROM links WHERE original_url = %s', (original_url,))
            dato = cursor.fetchone()
        conn.close()
        return dato is not None

    @staticmethod
    def generar_codigo_unico(length=6):
        alphabet = string.ascii_letters + string.digits
        while True:
            code = ''.join(secrets.choice(alphabet) for _ in range(length))
            conn = get_mysql_connection()
            with conn.cursor() as cursor:
                cursor.execute('SELECT id FROM links WHERE short_code = %s', (code,))
                existe = cursor.fetchone()
            conn.close()
            if not existe:
                return code

    @staticmethod
    def crear_link(original_url, short_code, description):
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute(
                'INSERT INTO links (original_url, short_code, description, created_at) '
                'VALUES (%s, %s, %s, %s)',
                (original_url, short_code, description, datetime.now())
            )
            conn.commit()
            link_id = cursor.lastrowid
        conn.close()
        return link_id

    @staticmethod
    def eliminar_link(link_id):
        conn = get_mysql_connection()
        with conn.cursor() as cursor:
            cursor.execute('DELETE FROM links WHERE id = %s', (link_id,))
            conn.commit()
        conn.close()
