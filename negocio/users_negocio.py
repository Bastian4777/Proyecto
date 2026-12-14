from auxiliares.constantes import ENDPOINTS
from negocio.api_cliente import ApiCliente


class UsersNegocio:
    URL = ENDPOINTS["users"]

    @classmethod
    def listar_todos(cls):
        return ApiCliente.obtener_todos(cls.URL)

    @classmethod
    def obtener_por_id(cls, user_id: int):
        return ApiCliente.obtener_por_id(cls.URL, user_id)

    @classmethod
    def crear(cls, name: str, username: str, email: str, phone: str, website: str):
        payload = {
            "name": name,
            "username": username,
            "email": email,
            "phone": phone,
            "website": website,
        }
        return ApiCliente.crear(cls.URL, payload)

    @classmethod
    def actualizar(cls, user_id: int, name: str, username: str, email: str, phone: str, website: str):
        payload = {
            "id": user_id,
            "name": name,
            "username": username,
            "email": email,
            "phone": phone,
            "website": website,
        }
        return ApiCliente.actualizar(cls.URL, user_id, payload)

    @classmethod
    def eliminar(cls, user_id: int):
        return ApiCliente.eliminar(cls.URL, user_id)