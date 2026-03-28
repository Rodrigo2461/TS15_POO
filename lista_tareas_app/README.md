# Lista de Tareas – To-Do App

**TS14 · Programación Orientada a Objetos**  
**Autor:** Miguel Cahuasqui

---

## Descripción

Aplicación de escritorio desarrollada con **Python + Tkinter** que permite gestionar una lista de tareas diarias con operaciones completas: agregar, marcar como completada y eliminar. Implementa eventos avanzados con `.bind()` (teclado y ratón) y respeta la arquitectura modular por capas estricta.

---

## Estructura del proyecto

```
lista_tareas_app/
│
├── main.py                        # Punto de entrada – orquestador
├── .gitignore                     # Excluye build/, dist/, __pycache__/
├── modelos/
│   ├── __init__.py
│   └── tarea.py                   # Clase Tarea con getters y setters
├── servicios/
│   ├── __init__.py
│   └── tarea_servicio.py          # Lógica CRUD: agregar, completar, eliminar, listar
└── ui/
    ├── __init__.py
    └── app_tkinter.py             # Interfaz gráfica + eventos .bind()
```

---

## Requisitos

- Python **3.10** o superior
- No requiere librerías externas para ejecutar (solo biblioteca estándar)
- Para compilar el ejecutable: `pip install pyinstaller`

---

## Cómo ejecutar

```bash
# 1. Clonar el repositorio
git clone https://github.com/<tu-usuario>/lista_tareas_app.git

# 2. Ingresar a la carpeta
cd lista_tareas_app

# 3. Ejecutar la aplicación
python main.py
```

---

## Funcionalidades

| Operación            | Botón / Evento                          |
|----------------------|-----------------------------------------|
| ➕ Añadir tarea       | Botón "Añadir" o tecla **Enter**        |
| ✔ Marcar completada  | Botón "Marcar" o **doble clic** en fila |
| 🗑 Eliminar tarea     | Botón "Eliminar" (pide confirmación)    |

Las tareas completadas cambian su texto a **gris** y muestran el prefijo `✔` en la tabla.

---

## Generar el ejecutable con PyInstaller

```bash
# Instalar PyInstaller (solo la primera vez)
pip install pyinstaller

# Compilar sin consola de fondo, en un solo archivo .exe
pyinstaller --noconsole --onefile --name TkMiApp main.py
```

El ejecutable se genera en la carpeta `dist/TkMiApp.exe`.  
Las carpetas `build/` y `dist/` están excluidas del repositorio vía `.gitignore`.

---

## Patrones aplicados

- **Inyección de Dependencias:** la UI recibe el servicio como parámetro en su constructor.
- **Encapsulamiento:** atributos privados con `@property` (getters/setters) en el modelo.
- **Separación de capas:** ninguna capa mezcla responsabilidades de otra.
- **Eventos avanzados:** `.bind('<Return>')` y `.bind('<Double-1>')` en la capa UI.