import secrets
import string

GRUPOS = [
    ("minúsculas", string.ascii_lowercase),
    ("mayúsculas", string.ascii_uppercase),
    ("números", string.digits),
    ("símbolos", string.punctuation),
]


def pedir_longitud():
    while True:
        entrada = input("Longitud de la contraseña (15 a 64): ").strip()
        # Quitamos ceros iniciales y evitamos convertir números enormes.
        entrada = entrada.lstrip("0")
        if entrada.isdecimal() and len(entrada) <= 2:
            longitud = int(entrada)
            if 15 <= longitud <= 64:
                return longitud
        print("Escribe un número entero entre 15 y 64.")


def preguntar_grupo(nombre):
    while True:
        respuesta = input(f"¿Incluir {nombre}? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Responde con s o n.")


def elegir_grupos():
    while True:
        elegidos = []
        for nombre, caracteres in GRUPOS:
            if preguntar_grupo(nombre):
                elegidos.append(caracteres)

        # Sin grupos no hay caracteres para generar la contraseña.
        if elegidos:
            return elegidos
        print("Selecciona al menos un grupo.")


def generar_contrasena(longitud, grupos):
    caracteres = "".join(grupos)
    resultado = []

    # Reservamos un carácter de cada grupo para garantizar su presencia.
    for grupo in grupos:
        resultado.append(secrets.choice(grupo))

    for _ in range(longitud - len(resultado)):
        resultado.append(secrets.choice(caracteres))

    # Mezclamos para que los caracteres reservados no queden al inicio.
    secrets.SystemRandom().shuffle(resultado)
    return "".join(resultado)


def main():
    longitud = pedir_longitud()
    grupos = elegir_grupos()
    contrasena = generar_contrasena(longitud, grupos)
    print("\nTu contraseña es:", contrasena)
    input("\nPresiona Enter para finalizar.")


if __name__ == "__main__":
    main()
