from datetime import datetime
from src.config.mongo_connection import get_mongo_connection


class LinkMongo:

    @staticmethod
    def crear_link(link_id, short_code, image_url):
        db = get_mongo_connection()
        db.link_images.insert_one({
            'link_id': link_id,
            'short_code': short_code,
            'image_url': image_url,
            'clicks': 0,
            'created_at': datetime.now()
        })

    @staticmethod
    def obtener_link(short_code):
        db = get_mongo_connection()
        return db.link_images.find_one({'short_code': short_code})

    @staticmethod
    def incrementar_clicks(short_code):
        db = get_mongo_connection()
        db.link_images.update_one(
            {'short_code': short_code},
            {'$inc': {'clicks': 1}}
        )

    @staticmethod
    def eliminar_link(short_code):
        db = get_mongo_connection()
        db.link_images.delete_one({'short_code': short_code})
