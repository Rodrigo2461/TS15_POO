# =============================================================================
# TS14 PROGRAMACION ORIENTADA A OBJETOS
# Realizado por: Miguel Cahuasqui
# Descripción: Punto de entrada y orquestador de la aplicación.
#              Instancia el servicio, lo inyecta en la interfaz gráfica
#              y arranca el bucle principal de eventos de Tkinter.
# =============================================================================

import tkinter as tk

from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import AppTkinter


def main() -> None:
    """
    Función principal que orquesta el arranque de la aplicación.

    Pasos:
        1. Crear la ventana raíz de Tkinter.
        2. Instanciar el servicio de tareas (lógica de negocio).
        3. Inyectar el servicio en la interfaz gráfica (patrón DI).
        4. Iniciar el bucle de eventos de Tkinter.
    """
    # Paso 1 – Ventana raíz de Tkinter
    root: tk.Tk = tk.Tk()

    # Paso 2 – Instanciar la capa de servicios
    servicio: TareaServicio = TareaServicio()

    # Paso 3 – Inyectar el servicio en la UI (Inyección de Dependencias)
    AppTkinter(root, servicio)

    # Paso 4 – Bucle principal de eventos
    root.mainloop()


# Guardia estándar de Python: ejecutar solo si este archivo es el punto de entrada
if __name__ == "__main__":
    main()