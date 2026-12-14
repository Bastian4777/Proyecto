import requests


class ApiCliente:
    @staticmethod
    def obtener_todos(url: str) -> tuple[bool, list | str]:
        try:
            respuesta = requests.get(url, timeout=10)
            if 200 <= respuesta.status_code < 300:
                return True, respuesta.json()
            return False, f"Error HTTP {respuesta.status_code}: No se pudieron obtener los registros."
        except requests.exceptions.RequestException as e:
            return False, f"Error de conexión con la API: {e}"

    @staticmethod
    def obtener_por_id(url: str, recurso_id: int) -> tuple[bool, dict | str]:
        try:
            respuesta = requests.get(f"{url}/{recurso_id}", timeout=10)
            if 200 <= respuesta.status_code < 300:
                return True, respuesta.json()
            if respuesta.status_code == 404:
                return False, f"Registro con ID {recurso_id} no encontrado (HTTP 404)."
            return False, f"Error HTTP {respuesta.status_code} al consultar el registro."
        except requests.exceptions.RequestException as e:
            return False, f"Error de conexión con la API: {e}"

    @staticmethod
    def crear(url: str, datos: dict) -> tuple[bool, dict | str]:
        try:
            respuesta = requests.post(url, json=datos, timeout=10)
            if 200 <= respuesta.status_code < 300:
                return True, respuesta.json()
            return False, f"Error HTTP {respuesta.status_code}: No se pudo crear el registro."
        except requests.exceptions.RequestException as e:
            return False, f"Error de conexión con la API: {e}"

    @staticmethod
    def actualizar(url: str, recurso_id: int, datos: dict) -> tuple[bool, dict | str]:
        try:
            respuesta = requests.put(f"{url}/{recurso_id}", json=datos, timeout=10)
            if 200 <= respuesta.status_code < 300:
                return True, respuesta.json()
            return False, f"Error HTTP {respuesta.status_code}: No se pudo actualizar el registro {recurso_id}."
        except requests.exceptions.RequestException as e:
            return False, f"Error de conexión con la API: {e}"

    @staticmethod
    def eliminar(url: str, recurso_id: int) -> tuple[bool, str]:
        try:
            respuesta = requests.delete(f"{url}/{recurso_id}", timeout=10)
            if 200 <= respuesta.status_code < 300:
                return True, f"Registro ID {recurso_id} eliminado correctamente (HTTP {respuesta.status_code})."
            return False, f"Error HTTP {respuesta.status_code}: No se pudo eliminar el registro {recurso_id}."
        except requests.exceptions.RequestException as e:
            return False, f"Error de conexión con la API: {e}"
        