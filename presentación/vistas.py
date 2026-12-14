import json


def mostrar_lista_registros(exito: bool, resultado: list | str, limite: int = 10) -> None:
    if not exito:
        print(f"\n[ERROR] {resultado}")
        return

    total = len(resultado)
    print(f"\n--- Registros encontrados: {total} (mostrando los primeros {min(limite, total)}) ---")
    for item in resultado[:limite]:
        print(json.dumps(item, indent=2, ensure_ascii=False))
        print("-" * 40)


def mostrar_registro_unico(exito: bool, resultado: dict | str, operacion: str = "Consulta") -> None:
    if not exito:
        print(f"\n[ERROR] {resultado}")
        return

    print(f"\n--- {operacion} exitosa ---")
    print(json.dumps(resultado, indent=2, ensure_ascii=False))


def mostrar_mensaje_eliminacion(exito: bool, mensaje: str) -> None:
    etiqueta = "[OK]" if exito else "[ERROR]"
    print(f"\n{etiqueta} {mensaje}")