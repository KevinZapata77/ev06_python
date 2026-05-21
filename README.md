# Sistema Modular de Configuración y Gestión de Usuarios

**Actividad:** GA1-220501093-04 AA1 EV06 — Python Avanzado  
**Programa:** Análisis y Desarrollo de Software — SENA  
**Ficha:** 3114227  

---

## Descripción

Aplicación de consola en Python que permite gestionar usuarios (registrar, listar y buscar) aplicando entornos virtuales, gestión de dependencias, variables de entorno y modularización profesional del proyecto.

---

## Estructura del proyecto

```
sistema_usuarios/
│── app/
│   │── __init__.py
│   │── usuarios/
│   │   │── __init__.py
│   │   │── gestor.py          # Registro, listado y búsqueda
│   │   │── validaciones.py    # Validaciones de datos
│   │
│   │── config/
│       │── __init__.py
│       │── settings.py        # Carga de variables de entorno
│
│── .env                       # Variables de entorno (no subir a GitHub)
│── .env.example               # Ejemplo de variables de entorno
│── main.py                    # Punto de entrada del programa
│── requirements.txt           # Dependencias del proyecto
│── README.md
```

---

## Requisitos previos

- Python 3.10 o superior
- Git

---

## Cómo crear el entorno virtual

### Usando `venv` (recomendado)

```bash
# Crear el entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Linux / macOS
source venv/bin/activate
```

### Usando `virtualenv`

```bash
pip install virtualenv
virtualenv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```

---

## Cómo instalar dependencias

```bash
pip install -r requirements.txt
```

### Usando `uv` (gestor moderno)

```bash
pip install uv
uv pip install -r requirements.txt
```

---

## Configurar variables de entorno

1. Copia el archivo `.env.example` y renómbralo a `.env`:

```bash
cp .env.example .env
```

2. Edita `.env` con tus valores:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

---

## Cómo ejecutar el proyecto

```bash
python main.py
```

---

## Explicación de módulos y paquetes

| Módulo | Responsabilidad |
|---|---|
| `app/config/settings.py` | Carga las variables del archivo `.env` usando `python-dotenv` |
| `app/usuarios/gestor.py` | Registro, listado y búsqueda de usuarios en memoria |
| `app/usuarios/validaciones.py` | Validaciones de nombre, edad y correo con excepciones propias |
| `main.py` | Menú principal y punto de entrada del programa |

Los archivos `__init__.py` convierten cada carpeta en un **paquete Python**, lo que permite importar módulos entre ellos usando rutas como `from app.usuarios.gestor import registrar_usuario`.

---

## Uso de variables de entorno

Las variables de entorno permiten separar la configuración del código. Gracias a `python-dotenv`, el archivo `.env` se carga automáticamente al iniciar la aplicación sin necesidad de exportarlas manualmente en la terminal.

```python
from dotenv import load_dotenv
import os

load_dotenv()
APP_NAME = os.getenv("APP_NAME")
```

El archivo `.env` **nunca se sube a GitHub** (se agrega al `.gitignore`). En su lugar se sube `.env.example` con los nombres de las variables pero sin valores sensibles.

---

## Reflexión final

Modularizar un proyecto significa dividir el código por responsabilidades claras, lo que facilita el mantenimiento, las pruebas y el trabajo en equipo. Los entornos virtuales aíslan las dependencias del proyecto para que no entren en conflicto con otras instalaciones de Python en el sistema. Las variables de entorno permiten manejar configuraciones sensibles (contraseñas, tokens, nombres de usuario) de forma segura sin exponerlas en el código fuente.

---

## Capturas de ejecución

### 1. Creación del entorno virtual
![Entorno virtual](capturas/captura1_venv.png)

### 2. Instalación de dependencias
![Dependencias](capturas/captura2_dependencias.png)

### 3. Ejecución del sistema
![Menú principal](capturas/captura3_menu.png)

### 4. Registrar usuario
![Registrar](capturas/captura4_registrar.png)

### 5. Listar usuarios
![Listar](capturas/captura5_listar.png)

### 6. Buscar usuario
![Buscar](capturas/captura6_buscar.png)

Capturas sugeridas:
- Creación del entorno virtual (`python -m venv venv`)
- Instalación de dependencias (`pip install -r requirements.txt`)
- Ejecución del sistema (`python main.py`)
- Registro, listado y búsqueda de un usuario
