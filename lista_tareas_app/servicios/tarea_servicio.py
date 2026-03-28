# TS14 PROGRAMACION ORIENTADA A OBJETOS
# Realizado por: Miguel Cahuasqui
# Descripción: Capa de lógica de negocio. Gestiona las operaciones
#              CRUD sobre la lista interna de tareas en memoria.
#              La interfaz gráfica nunca accede directamente a los datos;
#              siempre pasa por los métodos de este servicio.

from modelos.tarea import Tarea


class TareaServicio:
    """
    Servicio encargado de gestionar el ciclo de vida de las tareas.
    Encapsula la lista privada de objetos Tarea y expone métodos
    claros para agregar, completar, eliminar y listar tareas.
    """

    def __init__(self) -> None:
        """
        Constructor del servicio.
        Inicializa la lista interna de tareas y el contador de IDs.
        Ambos atributos son privados para garantizar el encapsulamiento.
        """
        # Lista privada que almacena los objetos Tarea en memoria
        self.__tareas: list[Tarea] = []

        # Contador auto-incremental para generar IDs únicos
        self.__contador_id: int = 1

    # ------------------------------------------------------------------
    # CREATE – Agregar una nueva tarea
    # ------------------------------------------------------------------
    def agregar(self, descripcion: str) -> tuple[bool, str]:
        """
        Crea un nuevo objeto Tarea y lo agrega a la lista interna.
        Valida que la descripción no sea una cadena vacía.

        Parámetros:
            descripcion (str): Texto de la nueva tarea.

        Retorna:
            tuple[bool, str]: (éxito, mensaje descriptivo del resultado).
        """
        # Validar que la descripción tenga contenido real
        if not descripcion.strip():
            return False, "La descripción de la tarea no puede estar vacía."

        # Crear la tarea con el ID actual y luego incrementar el contador
        nueva_tarea: Tarea = Tarea(self.__contador_id, descripcion.strip())
        self.__tareas.append(nueva_tarea)
        self.__contador_id += 1

        return True, f"Tarea '{nueva_tarea.descripcion}' agregada con éxito."

    # ------------------------------------------------------------------
    # READ – Obtener todas las tareas
    # ------------------------------------------------------------------
    def listar(self) -> list[Tarea]:
        """
        Retorna una copia de la lista completa de tareas registradas.
        Se entrega una copia para proteger el estado interno del servicio.

        Retorna:
            list[Tarea]: Lista con todos los objetos Tarea actuales.
        """
        return list(self.__tareas)

    # ------------------------------------------------------------------
    # UPDATE – Marcar una tarea como completada
    # ------------------------------------------------------------------
    def completar(self, id_tarea: int) -> tuple[bool, str]:
        """
        Busca la tarea por su ID y cambia su estado a completada.
        Si la tarea ya estaba completada, informa al usuario.

        Parámetros:
            id_tarea (int): ID de la tarea a marcar como completada.

        Retorna:
            tuple[bool, str]: (éxito, mensaje descriptivo del resultado).
        """
        tarea: Tarea | None = self.__buscar_por_id(id_tarea)

        if tarea is None:
            return False, f"No se encontró ninguna tarea con el ID {id_tarea}."

        if tarea.estado_completado:
            return False, f"La tarea '{tarea.descripcion}' ya estaba marcada como completada."

        # Usar el setter para actualizar el estado de la tarea
        tarea.estado_completado = True
        return True, f"Tarea '{tarea.descripcion}' marcada como completada."

    # ------------------------------------------------------------------
    # DELETE – Eliminar una tarea por ID
    # ------------------------------------------------------------------
    def eliminar(self, id_tarea: int) -> tuple[bool, str]:
        """
        Elimina de la lista la tarea cuyo ID coincida con el parámetro.

        Parámetros:
            id_tarea (int): ID de la tarea a eliminar.

        Retorna:
            tuple[bool, str]: (éxito, mensaje descriptivo del resultado).
        """
        tarea: Tarea | None = self.__buscar_por_id(id_tarea)

        if tarea is None:
            return False, f"No se encontró ninguna tarea con el ID {id_tarea}."

        self.__tareas.remove(tarea)
        return True, f"Tarea '{tarea.descripcion}' eliminada correctamente."

    # ------------------------------------------------------------------
    # Método privado auxiliar – Buscar tarea por ID
    # ------------------------------------------------------------------
    def __buscar_por_id(self, id_tarea: int) -> "Tarea | None":
        """
        Método interno que recorre la lista buscando la tarea
        cuyo ID coincida con el parámetro recibido.

        Parámetros:
            id_tarea (int): ID a buscar.

        Retorna:
            Tarea | None: El objeto encontrado, o None si no existe.
        """
        for tarea in self.__tareas:
            if tarea.id_tarea == id_tarea:
                return tarea
        return None