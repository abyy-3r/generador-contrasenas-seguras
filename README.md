<div align="center">

<img src="[https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&pause=1000&color=FF69B4&center=true&vCenter=true&width=780&lines=%E2%98%BD+GENERADOR+SEGURO+DE+CONTRASE%C3%91AS+%E2%98%BE;Aplicaci%C3%B3n+de+Escritorio+y+Evaluador+de+Entrop%C3%ADa](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&pause=1000&color=FF69B4&center=true&vCenter=true&width=780&lines=%E2%98%BD+GENERADOR+SEGURO+DE+CONTRASE%C3%91AS+%E2%98%BE;Aplicaci%C3%B3n+de+Escritorio+y+Evaluador+de+Entrop%C3%ADa)" alt="Título animado" />

![Python](https://img.shields.io/badge/PYTHON-3.15-ff69b4?style=for-the-badge&logo=python&logoColor=white)
![UIDE](https://img.shields.io/badge/UIDE-L%C3%93GICA_DE_PROGRAMACI%C3%93N-c39bd3?style=for-the-badge)
![Status](https://img.shields.io/badge/ESTADO-COMPLETADO_100%25_(ENTREGA_FINAL)-ff69b4?style=for-the-badge)

<br>

**✮ Aplicación de escritorio en Python (arquitectura de 3 capas) enfocada en la generación criptográfica de credenciales, el cálculo matemático de entropía y la concientización sobre seguridad digital. ✮**

</div>

## 📌 Información General del Proyecto
- **Proyecto Integrador:** *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas* — Generador Seguro de Contraseñas y Evaluador de Entropía.
- **Integrantes:** Briana Abigail Dueñas Granda
- **Institución:** Universidad Internacional del Ecuador (UIDE)
- **Carrera:** Ingeniería en Ciencia de Datos
- **Asignatura:** Lógica de Programación (Entrega Final)
- **Fecha:** Diciembre 2026

## 🎯 Objetivo del Sistema
Desarrollar una aplicación de escritorio funcional, modular y verificable mediante diagramas de flujo y arquitectura de software que permita automatizar la generación de contraseñas criptográficamente seguras, cuantificar su fortaleza mediante reglas lógicas y bits de entropía ($E = L \times \log_2(N)$), y facilitar su copiado inmediato al portapapeles del sistema operativo.

## ✨ Descripción de Funcionalidades
El sistema opera bajo una **arquitectura en tres capas** (Presentación en `tkinter`, Lógica de Negocio en funciones puras y Servicios Criptográficos/SO) e integra las siguientes funcionalidades principales:
- ⚙️ **Configuración y Validación de Parámetros:** Permite definir la longitud deseada (`8` a `64` caracteres) y seleccionar los conjuntos activos (mayúsculas, minúsculas, números y símbolos `!@#$%&*`), validando entradas erróneas antes de procesar.
- 🔑 **Generación Criptográfica Garantizada:** Construye la contraseña mediante el módulo `secrets` (CSPRNG), asegurando al menos un carácter de cada tipo seleccionado antes de completar la longitud con un bucle `while` y mezclar aleatoriamente el resultado.
- 🛡️ **Evaluación de Fortaleza y Cálculo de Entropía:** Clasifica la clave en tiempo real (**DÉBIL**, **MEDIA** o **FUERTE**) según longitud y diversidad de caracteres, y calcula su entropía en bits ($E = L \times \log_2(N)$), tanto para claves generadas como para contraseñas escritas manualmente por el usuario.
- 📋 **Copiado al Portapapeles:** Transfiere la contraseña generada directamente al portapapeles del sistema operativo con un solo clic mediante el adaptador de `tkinter`.

## 🛠️ Tecnologías y Librerías Utilizadas
- **Lenguaje:** Python 3.15
- **Paradigma y Arquitectura:** Programación Estructurada, Funciones Puras y Arquitectura en 3 Capas
- **Entorno y Modelado:** Visual Studio Code / draw.io / PyInstaller (`.exe`)
- **Librerías Nativas (sin dependencias externas):**
  - `tkinter`: Interfaz gráfica de usuario (Capa 1) y acceso al portapapeles del sistema.
  - `secrets`: Generador de números pseudoaleatorios criptográficamente seguros (CSPRNG).
  - `math`: Cálculo logarítmico (`math.log2`) para determinar los bits de entropía.
  - `string`: Definición estándar de alfabetos (mayúsculas, minúsculas y dígitos).

## 🚀 Preparación del Entorno e Instalación
Este proyecto utiliza exclusivamente librerías estándar de Python, por lo que **no requiere instalar dependencias externas ni entornos virtuales**.

1. **Clonar o descargar el repositorio:**
   ```bash
   git clone https://github.com/abyy-3r/generador-contrasenas-seguras.git
   cd generador-contrasenas-seguras
   ```
   *(También puedes descargarlo directamente desde GitHub haciendo clic en **Code → Download ZIP**).*

2. **Verificar la instalación de Python:**
   ```bash
   py --version
   ```

## 💻 Ejecución del Sistema
1. Abre una terminal en la carpeta raíz del proyecto (`generador-contrasenas-seguras`).
2. Ejecuta la aplicación gráfica:
   ```bash
   py codigo/generador.py
   ```
   *(Si cuentas con el ejecutable empaquetado `GeneradorContrasenas.exe`, basta con abrirlo mediante doble clic sin necesidad de consola).*

3. **Flujo de uso en la ventana:**
   - Ajusta la longitud (`8` a `64`) y marca las casillas de los tipos de caracteres deseados (`A-Z`, `a-z`, `0-9`, `!@#$%&*`).
   - Haz clic en **Generar Contraseña Segura** para obtener la clave, su nivel de fortaleza (**DÉBIL**, **MEDIA** o **FUERTE**) y sus bits de entropía.
   - Opcionalmente, escribe o pega cualquier contraseña en el cuadro de texto para auditar su fortaleza y entropía en tiempo real.
   - Haz clic en **Copiar al Portapapeles** para utilizarla de inmediato.

## 📂 Estructura del Repositorio
```text
generador-contrasenas-seguras/
├── README.md                                  # Documentación técnica del proyecto
├── codigo/
│   └── generador.py                           # Código fuente completo (aplicación en 3 capas)
├── diagramas/
│   ├── flujo_generar_contrasena.pdf           # Diagrama de flujo en PDF: Generación
│   ├── flujo_generar_contrasena.png           # Diagrama de flujo algorítmico: Generación
│   ├── flujo_evaluar_fortaleza.pdf            # Diagrama de flujo en PDF: Evaluación
│   ├── flujo_evaluar_fortaleza.png            # Diagrama de flujo algorítmico: Evaluación
│   ├── Generador seguro de contraseñas-Diagrama de arquitectura .drawio (1).png
│   └── Generador seguro de contraseñas-Diagramas funcionales (casos de uso u otros) .drawio (1).png
└── documentacion/
    ├── Proyecto Integrador Generador seguro de contraseñas.pdf
    └── cronograma_proyecto_integrador.xlsx
```

## 👩‍💻 Información Académica
- **Autora:** Briana Abigail Dueñas Granda
- **Institución:** Universidad Internacional del Ecuador (UIDE)
- **Carrera:** Ingeniería en Ciencia de Datos
- **Asignatura:** Lógica de Programación 
