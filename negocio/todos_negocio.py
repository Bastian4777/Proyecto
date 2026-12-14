from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class TodosNegocio:
    URL = ENDPOINTS["todos"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, todo_id: int):
        return ApiCliente.obtener_por_id(cls.URL, todo_id)

    @classmethod
    def crear(cls, user_id: int, title: str, completed: bool):
        payload = {"userId": user_id, "title": title, "completed": completed}
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, todo_id: int, user_id: int, title: str, completed: bool):
        payload = {"id": todo_id, "userId": user_id, "title": title, "completed": completed}
        return ApiCliente.actualizar(cls.URL, todo_id, payload)

    @classmethod
    def eliminar(cls, todo_id: int):
        return ApiCliente.eliminar(cls.URL, todo_id)