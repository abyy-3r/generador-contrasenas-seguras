"""
Programa: Generador Seguro de Contraseñas y Evaluador de Entropía
Materia: Lógica de Programación - UIDE
Estudiante: Briana Abigail Dueñas Granda
Versión Final 1.0: Aplicación de escritorio (3 capas) con tkinter, secrets y entropía
"""

import math
import secrets
import string
import tkinter as tk
from tkinter import messagebox

# Símbolos que usa el Diagrama de Flujo 1: pool = pool + "!@#$%&*"
SIMBOLOS = "!@#$%&*"


# ==============================================================================
# CAPA 2: LÓGICA DE NEGOCIO Y CAPA 3: SERVICIOS CRIPTOGRÁFICOS (CSPRNG)
# ==============================================================================

def validar_configuracion(longitud_texto, mayus, minus, num, simb):
    """Valida que la longitud sea un entero entre 8 y 64 y haya al menos un tipo."""
    if not longitud_texto.isdecimal():
        return False, "La longitud debe ser un número entero.", 0

    longitud = int(longitud_texto)
    if not 8 <= longitud <= 64:
        return False, "Longitud inválida. Debe estar entre 8 y 64.", 0

    if not (mayus or minus or num or simb):
        return False, "Seleccione al menos un tipo de carácter.", 0

    return True, "", longitud


def generar_contrasena(longitud, incluir_mayus, incluir_minus, incluir_num, incluir_simb):
    """Genera la contraseña siguiendo el Diagrama de Flujo 1 (CSPRNG con secrets)."""
    pool = ""
    contrasena = ""

    # Rombos "if": cada tipo elegido se agrega al pool y garantiza 1 carácter de ese tipo
    if incluir_mayus:
        pool = pool + string.ascii_uppercase
        contrasena = contrasena + secrets.choice(string.ascii_uppercase)
    if incluir_minus:
        pool = pool + string.ascii_lowercase
        contrasena = contrasena + secrets.choice(string.ascii_lowercase)
    if incluir_num:
        pool = pool + string.digits
        contrasena = contrasena + secrets.choice(string.digits)
    if incluir_simb:
        pool = pool + SIMBOLOS
        contrasena = contrasena + secrets.choice(SIMBOLOS)

    # Bucle "while": completar hasta la longitud pedida con caracteres del pool
    i = len(contrasena)
    while i < longitud:
        caracter = secrets.choice(pool)
        contrasena = contrasena + caracter
        i = i + 1

    # Mezclar el orden para que los caracteres garantizados no queden siempre al inicio
    caracteres = list(contrasena)
    secrets.SystemRandom().shuffle(caracteres)
    contrasena = "".join(caracteres)

    return contrasena


def calcular_entropia(contrasena):
    """Calcula los bits de entropía matemática: E = L * log2(N)."""
    if not contrasena:
        return 0.0

    tamano_alfabeto = 0
    if any(c.isupper() for c in contrasena):
        tamano_alfabeto += len(string.ascii_uppercase)
    if any(c.islower() for c in contrasena):
        tamano_alfabeto += len(string.ascii_lowercase)
    if any(c.isdigit() for c in contrasena):
        tamano_alfabeto += len(string.digits)
    if any(c in string.punctuation for c in contrasena):
        tamano_alfabeto += len(string.punctuation)

    if tamano_alfabeto == 0:
        return 0.0

    return round(len(contrasena) * math.log2(tamano_alfabeto), 2)


def evaluar_fortaleza(contrasena):
    """Evalúa fortaleza por reglas (flujo exacto) y calcula bits de entropía."""
    puntos = 0
    longitud = len(contrasena)

    if longitud >= 12:
        puntos += 2
    elif longitud >= 8:
        puntos += 1

    tiene_mayus = any(c.isupper() for c in contrasena)
    tiene_minus = any(c.islower() for c in contrasena)
    tiene_num = any(c.isdigit() for c in contrasena)
    tiene_simb = any(c in string.punctuation for c in contrasena)

    # Igual que el Diagrama de Flujo 2: un solo punto por combinar mayúsculas y minúsculas
    if tiene_mayus and tiene_minus:
        puntos += 1
    if tiene_num:
        puntos += 1
    if tiene_simb:
        puntos += 1

    entropia = calcular_entropia(contrasena)

    if puntos >= 5:
        return "FUERTE", "#2e7d32", entropia
    if puntos >= 3:
        return "MEDIA", "#ef6c00", entropia
    return "DÉBIL", "#c62828", entropia


# ==============================================================================
# CAPA 1: PRESENTACIÓN (UI) Y ADAPTADOR DE PORTAPAPELES
# ==============================================================================

class AplicacionContrasenas:
    """Controlador principal de la interfaz gráfica del generador."""

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Generador Seguro de Contraseñas - UIDE")
        self.ventana.geometry("460x520")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#fdf6f9")

        self.var_longitud = tk.StringVar(value="16")
        self.var_mayus = tk.BooleanVar(value=True)
        self.var_minus = tk.BooleanVar(value=True)
        self.var_num = tk.BooleanVar(value=True)
        self.var_simb = tk.BooleanVar(value=True)
        self.var_resultado = tk.StringVar(value="")

        self._construir_interfaz()

    def _construir_interfaz(self):
        """Construye los componentes visuales de la Capa 1."""
        titulo = tk.Label(
            self.ventana,
            text="🔐 Generador Seguro de Contraseñas",
            font=("Segoe UI", 14, "bold"),
            bg="#fdf6f9",
            fg="#880e4f",
        )
        titulo.pack(pady=(16, 10))

        # --- Formulario de configuración ---
        marco_config = tk.LabelFrame(
            self.ventana,
            text=" Configuración de Parámetros ",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#4a148c",
            padx=15,
            pady=10,
        )
        marco_config.pack(fill="x", padx=22, pady=5)

        fila_long = tk.Frame(marco_config, bg="#ffffff")
        fila_long.pack(fill="x", pady=(0, 8))

        tk.Label(
            fila_long,
            text="Longitud (8 a 64):",
            font=("Segoe UI", 10),
            bg="#ffffff",
        ).pack(side="left")

        spin_long = tk.Spinbox(
            fila_long,
            from_=8,
            to=64,
            textvariable=self.var_longitud,
            width=6,
            font=("Segoe UI", 10),
            justify="center",
        )
        spin_long.pack(side="right")

        opciones = [
            ("Incluir mayúsculas (A-Z)", self.var_mayus),
            ("Incluir minúsculas (a-z)", self.var_minus),
            ("Incluir números (0-9)", self.var_num),
            ("Incluir símbolos (!@#$%&*)", self.var_simb),
        ]
        for texto, variable in opciones:
            tk.Checkbutton(
                marco_config,
                text=texto,
                variable=variable,
                font=("Segoe UI", 10),
                bg="#ffffff",
                activebackground="#ffffff",
                anchor="w",
            ).pack(fill="x", pady=1)

        # --- Botón generar contraseña ---
        btn_generar = tk.Button(
            self.ventana,
            text="Generar Contraseña Segura",
            command=self._accion_generar,
            font=("Segoe UI", 11, "bold"),
            bg="#ad1457",
            fg="#ffffff",
            activebackground="#880e4f",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            pady=7,
        )
        btn_generar.pack(fill="x", padx=22, pady=(12, 8))

        # --- Panel de visualización e indicador ---
        marco_salida = tk.LabelFrame(
            self.ventana,
            text=" Resultado y Análisis de Seguridad ",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#4a148c",
            padx=15,
            pady=10,
        )
        marco_salida.pack(fill="x", padx=22, pady=5)

        caja_clave = tk.Entry(
            marco_salida,
            textvariable=self.var_resultado,
            font=("Consolas", 12, "bold"),
            justify="center",
            bd=1,
            relief="solid",
        )
        caja_clave.pack(fill="x", ipady=5, pady=(0, 8))

        # Permite también evaluar cualquier clave que el usuario pegue o escriba
        caja_clave.bind("<KeyRelease>", self._accion_evaluar_manual)

        self.lbl_fortaleza = tk.Label(
            marco_salida,
            text="Fortaleza: ---",
            font=("Segoe UI", 10, "bold"),
            bg="#ffffff",
            fg="#555555",
        )
        self.lbl_fortaleza.pack()

        self.lbl_entropia = tk.Label(
            marco_salida,
            text="Entropía calculada: 0.0 bits",
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#333333",
        )
        self.lbl_entropia.pack(pady=(2, 8))

        # --- Botón copiar contraseña ---
        btn_copiar = tk.Button(
            marco_salida,
            text="📋 Copiar al Portapapeles",
            command=self._accion_copiar,
            font=("Segoe UI", 10, "bold"),
            bg="#e1bee7",
            fg="#4a148c",
            activebackground="#ce93d8",
            relief="flat",
            cursor="hand2",
            pady=5,
        )
        btn_copiar.pack(fill="x")

    def _actualizar_indicadores(self, contrasena):
        """Actualiza las etiquetas de fortaleza y entropía en pantalla."""
        if not contrasena:
            self.lbl_fortaleza.config(text="Fortaleza: ---", fg="#555555")
            self.lbl_entropia.config(text="Entropía calculada: 0.0 bits")
            return

        nivel, color, entropia = evaluar_fortaleza(contrasena)
        self.lbl_fortaleza.config(text=f"Fortaleza: {nivel}", fg=color)
        self.lbl_entropia.config(text=f"Entropía calculada: {entropia} bits")

    def _accion_generar(self):
        """Orquesta la validación, generación y evaluación al pulsar el botón."""
        valido, mensaje_error, longitud = validar_configuracion(
            self.var_longitud.get().strip(),
            self.var_mayus.get(),
            self.var_minus.get(),
            self.var_num.get(),
            self.var_simb.get(),
        )
        if not valido:
            messagebox.showwarning("Configuración inválida", mensaje_error)
            return

        contrasena = generar_contrasena(
            longitud,
            self.var_mayus.get(),
            self.var_minus.get(),
            self.var_num.get(),
            self.var_simb.get(),
        )
        # Igual que el Diagrama de Flujo 1: primero se evalúa la fortaleza y luego se muestra
        self._actualizar_indicadores(contrasena)
        self.var_resultado.set(contrasena)

    def _accion_evaluar_manual(self, _evento):
        """Evalúa en tiempo real si el usuario escribe una contraseña en la caja."""
        self._actualizar_indicadores(self.var_resultado.get())

    def _accion_copiar(self):
        """Usa el adaptador del portapapeles del sistema operativo."""
        contrasena = self.var_resultado.get()
        if not contrasena:
            messagebox.showinfo("Aviso", "Primero genera o escribe una contraseña.")
            return

        self.ventana.clipboard_clear()
        self.ventana.clipboard_append(contrasena)
        self.ventana.update()
        messagebox.showinfo("Copiado", "Contraseña copiada al portapapeles.")


def main():
    """Punto de entrada principal de la aplicación."""
    raiz = tk.Tk()
    AplicacionContrasenas(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
