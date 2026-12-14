from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class CommentsNegocio:
    URL = ENDPOINTS["comments"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, comment_id: int):
        return ApiCliente.obtener_por_id(cls.URL, comment_id)

    @classmethod
    def crear(cls, post_id: int, name: str, email: str, body: str):
        payload = {"postId": post_id, "name": name, "email": email, "body": body}
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, comment_id: int, post_id: int, name: str, email: str, body: str):
        payload = {"id": comment_id, "postId": post_id, "name": name, "email": email, "body": body}
        return ApiCliente.actualizar(cls.URL, comment_id, payload)

    @classmethod
    def eliminar(cls, comment_id: int):
        return ApiCliente.eliminar(cls.URL, comment_id)