"""
Programa: Generador de Contraseñas Seguras
Materia: Lógica de Programación - UIDE
Estudiante: Briana Abigail Dueñas Granda
Paso 2: Generación de contraseñas con secrets y evaluación básica de fortaleza
"""

import secrets
import string

# Respuestas que cuentan como "sí" en las preguntas s/n
AFIRMATIVO = ("s", "si", "sí")


def mostrar_menu():
    """Muestra las opciones principales del programa en consola."""
    print("\n🔐 Generador de Contraseñas Seguras")
    print("-----------------------------------")
    print(" 1. Generar nueva contraseña")
    print(" 2. Evaluar fortaleza")
    print(" 3. Salir")
    print("-----------------------------------")


# Valida la respuesta con un bucle while hasta recibir s/si/sí o n/no
def preguntar_si_no(pregunta):
    """Insiste con un bucle while hasta recibir una respuesta afirmativa o negativa."""
    while True:
        respuesta = input(pregunta).strip().lower()

        if respuesta in AFIRMATIVO:
            return True
        elif respuesta in ("n", "no"):
            return False
        else:
            print("Respuesta inválida. Ingresa s o n.")


def solicitar_parametros():
    """Solicita y valida la longitud (8 a 64) y los tipos de caracteres."""
    # Bucle while para validar que la longitud esté entre 8 y 64 caracteres
    while True:
        entrada = input("\nIngresa la longitud deseada (8 a 64): ").strip()
        # isdecimal() solo acepta dígitos 0-9
        if entrada.isdecimal():
            longitud = int(entrada)
            if 8 <= longitud <= 64:
                break
            else:
                print("Error: longitud inválida. Debe estar entre 8 y 64.")
        else:
            print("Error: debes ingresar un número entero.")

    # Bucle while para asegurar que al menos un tipo de carácter sea seleccionado
    while True:
        incluir_mayus = preguntar_si_no("¿Incluir mayúsculas? (s/n): ")
        incluir_minus = preguntar_si_no("¿Incluir minúsculas? (s/n): ")
        incluir_num = preguntar_si_no("¿Incluir números? (s/n): ")
        incluir_simb = preguntar_si_no("¿Incluir símbolos? (s/n): ")

        if incluir_mayus or incluir_minus or incluir_num or incluir_simb:
            return longitud, incluir_mayus, incluir_minus, incluir_num, incluir_simb
        else:
            print("Error: seleccione al menos un tipo de carácter.")


def generar_contrasena(longitud, incluir_mayus, incluir_minus, incluir_num, incluir_simb):
    """Genera una contraseña asegurando al menos un carácter de cada tipo elegido."""
    caracteres_permitidos = ""
    lista_contrasena = []

    if incluir_mayus:
        caracteres_permitidos += string.ascii_uppercase
        lista_contrasena.append(secrets.choice(string.ascii_uppercase))

    if incluir_minus:
        caracteres_permitidos += string.ascii_lowercase
        lista_contrasena.append(secrets.choice(string.ascii_lowercase))

    if incluir_num:
        caracteres_permitidos += string.digits
        lista_contrasena.append(secrets.choice(string.digits))

    if incluir_simb:
        caracteres_permitidos += string.punctuation
        lista_contrasena.append(secrets.choice(string.punctuation))

    faltantes = longitud - len(lista_contrasena)

    for _ in range(faltantes):
        letra_azar = secrets.choice(caracteres_permitidos)
        lista_contrasena.append(letra_azar)

    secrets.SystemRandom().shuffle(lista_contrasena)
    return "".join(lista_contrasena)


def evaluar_fortaleza(contrasena):
    """Evalúa la longitud y diversidad de caracteres de una contraseña."""
    puntaje = 0

    if len(contrasena) >= 12:
        puntaje += 2
    elif len(contrasena) >= 8:
        puntaje += 1

    tiene_mayus = False
    tiene_minus = False
    tiene_num = False
    tiene_simb = False

    for caracter in contrasena:
        if caracter.isupper():
            tiene_mayus = True
        elif caracter.islower():
            tiene_minus = True
        elif caracter.isdigit():
            tiene_num = True
        elif caracter in string.punctuation:
            tiene_simb = True

    if tiene_mayus:
        puntaje += 1
    if tiene_minus:
        puntaje += 1
    if tiene_num:
        puntaje += 1
    if tiene_simb:
        puntaje += 1

    if puntaje >= 5:
        return "Fuerte"
    elif puntaje >= 3:
        return "Media"
    else:
        return "Débil"


def main():
    """Función principal que controla el ciclo del menú del programa."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            (
                longitud,
                incluir_mayus,
                incluir_minus,
                incluir_num,
                incluir_simb,
            ) = solicitar_parametros()
            contrasena = generar_contrasena(
                longitud, incluir_mayus, incluir_minus, incluir_num, incluir_simb
            )
            fortaleza = evaluar_fortaleza(contrasena)
            print(f"\nContraseña generada: {contrasena}")
            print(f"Fortaleza estimada: {fortaleza}")
        elif opcion == "2":
            clave = input("\nIngresa la contraseña a evaluar: ").strip()
            if clave:
                fortaleza = evaluar_fortaleza(clave)
                print(f"Fortaleza estimada: {fortaleza}")
            else:
                print("Error: debes ingresar una contraseña.")
        elif opcion == "3":
            print("\nGracias por usar el generador :) \nHasta pronto.")
            break
        else:
            print("Opción inválida. Elige 1, 2 o 3.")


if __name__ == "__main__":
    main()

