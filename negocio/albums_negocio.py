from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class AlbumsNegocio:
    URL = ENDPOINTS["albums"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, album_id: int):
        return ApiCliente.obtener_por_id(cls.URL, album_id)

    @classmethod
    def crear(cls, user_id: int, title: str):
        payload = {"userId": user_id, "title": title}
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, album_id: int, user_id: int, title: str):
        payload = {"id": album_id, "userId": user_id, "title": title}
        return ApiCliente.actualizar(cls.URL, album_id, payload)

    @classmethod
    def eliminar(cls, album_id: int):
        return ApiCliente.eliminar(cls.URL, album_id)