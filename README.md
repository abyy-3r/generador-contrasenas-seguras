<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&pause=1000&color=FF69B4&center=true&vCenter=true&width=780&lines=%E2%98%BD+GENERADOR+SEGURO+DE+CONTRASE%C3%91AS+%E2%98%BE;Aplicaci%C3%B3n+de+Escritorio+y+Evaluador+de+Entrop%C3%ADa" alt="Título animado" />

![Python](https://img.shields.io/badge/PYTHON-3.15-ff69b4?style=for-the-badge&logo=python&logoColor=white)
![UIDE](https://img.shields.io/badge/UIDE-L%C3%93GICA_DE_PROGRAMACI%C3%93N-c39bd3?style=for-the-badge)
![Status](https://img.shields.io/badge/ESTADO-COMPLETADO_100%25_(ENTREGA_FINAL)-ff69b4?style=for-the-badge)

<br>

**✮ Aplicación de escritorio en Python (arquitectura en tres capas) que genera contraseñas con aleatoriedad criptográfica, evalúa su fortaleza y entropía, y permite copiarlas al portapapeles. ✮**

</div>

## 📌 Información General del Proyecto
- **Proyecto Integrador:** *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas* — Generador Seguro de Contraseñas
- **Integrantes:** Briana Abigail Dueñas Granda
- **Institución:** Universidad Internacional del Ecuador (UIDE)
- **Carrera:** Ingeniería en Ciencia de Datos
- **Asignatura:** Lógica de Programación (Entrega Final)

## 🎯 Objetivo del Sistema
Ofrecer una aplicación de escritorio, hecha en Python, que genere contraseñas con aleatoriedad criptográfica según los parámetros que elija la persona, evalúe qué tan fuertes son y permita copiarlas al portapapeles. **El sistema no guarda contraseñas ni usa internet.**

## ✨ Funcionalidades Principales
1. ⚙️ **Configurar parámetros:** Longitud entre `8` y `64` caracteres, y tipos de carácter a incluir (mayúsculas `A-Z`, minúsculas `a-z`, números `0-9` y símbolos `!@#$%&*`).
2. 🛡️ **Validar la configuración:** Rechaza una longitud fuera de rango, un valor que no sea un número entero y una configuración sin ningún tipo de carácter seleccionado.
3. 🔑 **Generar una contraseña segura:** Utiliza el módulo `secrets` de Python (CSPRNG). Cada tipo elegido aporta al menos un carácter garantizado, el resto se completa con un bucle `while` desde el conjunto de caracteres permitido y al final se mezcla el orden.
4. 📊 **Evaluar la fortaleza y entropía:** Clasifica en **DÉBIL**, **MEDIA** o **FUERTE** mediante un sistema de puntos (longitud y diversidad de caracteres) y calcula la entropía en bits con $E = L \times \log_2(N)$. También evalúa en tiempo real cualquier contraseña que se escriba o pegue en la caja de resultado.
5. 📋 **Copiar al portapapeles:** Transfiere la contraseña generada directamente al portapapeles del sistema operativo con un solo clic.

## 🏗️ Arquitectura en Tres Capas
La aplicación está organizada en tres capas independientes, en correspondencia directa con el diagrama de arquitectura:

| Capa | Contenido |
| :--- | :--- |
| **1. Presentación (UI)** | Formulario de configuración, botón de generar, panel de visualización de contraseña, indicador de fortaleza y botón de copiar (`tkinter`). |
| **2. Lógica de negocio** | Funciones `validar_configuracion`, `generar_contrasena`, `evaluar_fortaleza` y `calcular_entropia` (separadas de la ventana). |
| **3. Servicios e infraestructura** | Generador criptográfico seguro (`secrets`) y adaptador del portapapeles del sistema operativo. |

## 🚀 Cómo Ejecutarlo
Requiere **Python 3** con `tkinter`, que viene incluido por defecto en los instaladores de Python para Windows y macOS (en Linux puede instalarse con `sudo apt install python3-tk`). **No necesita instalar paquetes externos.**

1. **Clonar o descargar el repositorio:**
   ```bash
   git clone https://github.com/abyy-3r/generador-contrasenas-seguras.git
   cd generador-contrasenas-seguras
   ```

2. **Ejecutar la aplicación gráfica:**
   ```bash
   python generador_contrasenas_gui.py
   ```
   *(En Windows también puede ejecutarse con `py generador_contrasenas_gui.py`).*

## 🎥 Video Explicativo y Demostrativo
- **Enlace al video (explicación del proyecto, código y demostración funcional):** [Ver video en Google Drive](https://drive.google.com/file/d/1i8bf_29jQ9L6u-Zz8MRGRHQAoy_YRGNi/view?usp=sharing)

## 📂 Estructura del Repositorio
```text
generador-contrasenas-seguras/
├── README.md                                                                                # Documentación técnica del proyecto
├── generador_contrasenas_gui.py                                                             # Código fuente de la aplicación (3 capas)
├── cronograma_proyecto_integrador.xlsx                                                      # Cronograma de planificación (semanas 1 a 8)
├── Proyecto Integrador Generador seguro de contraseñas.pdf                                  # Informe completo del proyecto integrador
└── diagramas/
    ├── Generador seguro de contraseñas-Diagramas funcionales (casos de uso u otros) .drawio (1).png
    ├── Generador seguro de contraseñas-Diagrama de arquitectura .drawio (1).png
    ├── flujo_generar_contrasena.drawio                                                      # Diagrama de flujo editable: Generación
    ├── flujo_generar_contrasena.png                                                         # Diagrama de flujo: Generación (corregido)
    ├── flujo_evaluar_fortaleza.drawio                                                       # Diagrama de flujo editable: Evaluación
    └── flujo_evaluar_fortaleza.png                                                          # Diagrama de flujo: Evaluación

```

## 📐 Diagramas del Sistema
- **Casos de uso:** Configurar parámetros, generar contraseña segura (incluye *validar la configuración*, *mostrar la contraseña* y *evaluar la fortaleza*) y copiar contraseña.
- **Arquitectura:** Tres capas (Presentación, Lógica de negocio y Servicios), tal como se detalla en la tabla superior.
- **Flujo de generación:** Validación de la longitud y de los tipos de carácter, armado del conjunto de caracteres (`pool`), un carácter garantizado por cada tipo, bucle `while` de completado, mezcla aleatoria y evaluación previa a mostrar.
- **Flujo de evaluación:** Sistema de puntos por longitud y tipos de carácter, cálculo de entropía y clasificación final.

## ⚠️ Limitaciones Conocidas
- La evaluación se basa en reglas estructurales y no detecta contraseñas comunes o predecibles (por ejemplo, `Password123!`).
- La entropía mostrada supone 32 símbolos posibles, pero el generador utiliza solo 7 (`!@#$%&*`), por lo que para las contraseñas generadas representa un valor optimista.
- La contraseña se copia al portapapeles sin borrarse automáticamente después de un tiempo.

## 💻 Información Académica
- **Autora:** Briana Abigail Dueñas Granda
- **Institución:** Universidad Internacional del Ecuador (UIDE)
- **Carrera:** Ingeniería en Ciencia de Datos
- **Asignatura:** Lógica de Programación
