from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class PostsNegocio:
    URL = ENDPOINTS["posts"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, post_id: int):
        return ApiCliente.obtener_por_id(cls.URL, post_id)

    @classmethod
    def crear(cls, user_id: int, title: str, body: str):
        payload = {"userId": user_id, "title": title, "body": body}
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, post_id: int, user_id: int, title: str, body: str):
        payload = {"id": post_id, "userId": user_id, "title": title, "body": body}
        return ApiCliente.actualizar(cls.URL, post_id, payload)

    @classmethod
    def eliminar(cls, post_id: int):
        return ApiCliente.eliminar(cls.URL, post_id)