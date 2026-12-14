from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class PhotosNegocio:
    URL = ENDPOINTS["photos"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, photo_id: int):
        return ApiCliente.obtener_por_id(cls.URL, photo_id)

    @classmethod
    def crear(cls, album_id: int, title: str, url: str, thumbnail_url: str):
        payload = {
            "albumId": album_id,
            "title": title,
            "url": url,
            "thumbnailUrl": thumbnail_url,
        }
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str):
        payload = {
            "id": photo_id,
            "albumId": album_id,
            "title": title,
            "url": url,
            "thumbnailUrl": thumbnail_url,
        }
        return ApiCliente.actualizar(cls.URL, photo_id, payload)

    @classmethod
    def eliminar(cls, photo_id: int):
        return ApiCliente.eliminar(cls.URL, photo_id)