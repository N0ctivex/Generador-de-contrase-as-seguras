import secrets
import string

LIMITES = (15, 64)
TIPOS = {
    "minúsculas": string.ascii_lowercase,
    "mayúsculas": string.ascii_uppercase,
    "números": string.digits,
    "símbolos": string.punctuation,
}


def pedir_longitud(): #Pedir al usuario el tamaño de la contraseña
    minimo, maximo = LIMITES #Asigna 15 a min y 64 a max
    while True:
        entrada = input(f"Longitud de la contraseña ({minimo} a {maximo}): ").strip()
        # Quitamos ceros iniciales y evitamos convertir números enormes.
        entrada = entrada.lstrip("0") #quitar los ceros iniciales para aceptar por eejemplo 0015 como 15
        if entrada.isdecimal() and len(entrada) <= len(str(maximo)):
            longitud = int(entrada) #convertir el numero entero para poder compararlo
            if minimo <= longitud <= maximo: #comprueba el intervalo incluye ambos extremos
                return longitud #devuelve el numero y termina la solucion
        print(f"Escribe un número entero entre {minimo} y {maximo}.")


def preguntar_tipo(nombre):
    while True:
        respuesta = input(f"¿Incluir {nombre}? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Responde con s o n.")


def elegir_tipos():
    while True:
        elegidos = []
        for nombre, caracteres in TIPOS.items():
            if preguntar_tipo(nombre):
                elegidos.append(caracteres)

        # Sin grupos no hay caracteres para generar la contraseña.
        if elegidos:
            return elegidos
        print("Selecciona al menos un grupo.")


def generar_contrasena(longitud, elegidos):
    minimo, maximo = LIMITES #recuperamos los limites para comprobar las llamadas a la funcion
    if not minimo <= longitud <= maximo: # Detecta longitudes inferiores a 15 o superiores a 64
        raise ValueError("Longitud fuera del intervalo númerico")
    if not elegidos or len(elegidos) > longitud or not all(elegidos): #Detecta una lista vacía, demasiados tipos o alguna cadena vacia
        raise ValueError("Selección de caracteres invalida")

    permitidos = "".join(elegidos) #une los conjuntos de cadenas sin separadores
    resultado = []
    # Reservamos un carácter de cada grupo para garantizar su presencia.
    for tipo in elegidos:
        resultado.append(secrets.choice(tipo))

    while len(resultado) < longitud:
        resultado.append(secrets.choice(permitidos))

    # Mezclamos para que los caracteres reservados no queden al inicio.
    secrets.SystemRandom().shuffle(resultado) #Mezcla la lista para que los caracteres obligatorios no querden siempre al incio
    return "".join(resultado)


def main(): 
    longitud = pedir_longitud()
    elegidos = elegir_tipos()
    contrasena = generar_contrasena(longitud, elegidos)
    print("\nTu contraseña es:", contrasena)
    input("\nPresiona Enter para finalizar.")


if __name__ == "__main__":
    main()
