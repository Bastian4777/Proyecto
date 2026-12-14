def solicitar_entero_positivo(mensaje: str) -> int:
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            print("Error: La entrada no puede estar vacía.")
            continue
        if not entrada.isdigit() or int(entrada) <= 0:
            print("Error: Debe ingresar un número entero positivo válido.")
            continue
        return int(entrada)


def solicitar_texto_no_vacio(mensaje: str) -> str:
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            print("Error: Este campo es obligatorio y no puede estar vacío.")
            continue
        return entrada


def solicitar_booleano(mensaje: str) -> bool:
    while True:
        entrada = input(f"{mensaje} (s/n): ").strip().lower()
        if entrada in ("s", "si", "sí", "true", "1"):
            return True
        if entrada in ("n", "no", "false", "0"):
            return False
        print("Error: Responda con 's' (sí) o 'n' (no).")