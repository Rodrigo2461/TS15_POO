# TS14 PROGRAMACION ORIENTADA A OBJETOS
# Realizado por: Miguel Cahuasqui
# Descripción: Define la clase Tarea como modelo de datos puro.
#              Incluye atributos privados con getters y setters
#              para respetar el principio de encapsulamiento.

class Tarea:
    """
    Clase que representa una tarea individual en la lista de pendientes.
    Utiliza atributos privados con propiedades (@property) para controlar
    el acceso y la modificación de los datos.
    """

    def __init__(self, id_tarea: int, descripcion: str) -> None:
        """
        Constructor de la tarea.

        Parámetros:
            id_tarea    (int): Identificador numérico único de la tarea.
            descripcion (str): Texto descriptivo de la tarea a realizar.
        """
        # Identificador único generado por el servicio
        self.__id_tarea: int = id_tarea

        # Descripción o texto de la tarea
        self.__descripcion: str = descripcion

        # Estado de completado: False = pendiente, True = completada
        self.__estado_completado: bool = False

    # ------------------------------------------------------------------
    # Getter: id_tarea
    # ------------------------------------------------------------------
    @property
    def id_tarea(self) -> int:
        """
        Getter que retorna el identificador único de la tarea.

        Retorna:
            int: ID de la tarea (solo lectura, no tiene setter).
        """
        return self.__id_tarea

    # ------------------------------------------------------------------
    # Getter y Setter: descripcion
    # ------------------------------------------------------------------
    @property
    def descripcion(self) -> str:
        """
        Getter que retorna la descripción de la tarea.

        Retorna:
            str: Texto de la tarea.
        """
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, nueva_descripcion: str) -> None:
        """
        Setter que actualiza la descripción de la tarea.
        Valida que el nuevo valor no sea una cadena vacía.

        Parámetros:
            nueva_descripcion (str): Nuevo texto para la tarea.

        Lanza:
            ValueError: Si la descripción está vacía.
        """
        if not nueva_descripcion.strip():
            raise ValueError("La descripción de la tarea no puede estar vacía.")
        self.__descripcion = nueva_descripcion.strip()

    # ------------------------------------------------------------------
    # Getter y Setter: estado_completado
    # ------------------------------------------------------------------
    @property
    def estado_completado(self) -> bool:
        """
        Getter que retorna el estado de completado de la tarea.

        Retorna:
            bool: True si la tarea está completada, False si está pendiente.
        """
        return self.__estado_completado

    @estado_completado.setter
    def estado_completado(self, valor: bool) -> None:
        """
        Setter que actualiza el estado de completado de la tarea.

        Parámetros:
            valor (bool): True para marcar como completada, False para pendiente.
        """
        self.__estado_completado = valor

    # ------------------------------------------------------------------
    # Representación legible del objeto
    # ------------------------------------------------------------------
    def __str__(self) -> str:
        """
        Retorna una representación legible del objeto Tarea.
        Útil para depuración y registro en consola.

        Retorna:
            str: Cadena con los datos principales de la tarea.
        """
        estado: str = "✔ Completada" if self.__estado_completado else "⏳ Pendiente"
        return f"Tarea(id={self.__id_tarea}, descripcion='{self.__descripcion}', estado={estado})"