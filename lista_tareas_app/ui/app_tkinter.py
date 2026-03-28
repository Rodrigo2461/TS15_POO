# TS14 PROGRAMACION ORIENTADA A OBJETOS
# Realizado por: Miguel Cahuasqui
# Descripción: Capa de interfaz gráfica. Construye la ventana, el formulario
#              de entrada, los botones de acción y el Treeview de tareas.
#              Implementa eventos avanzados con .bind() para interacción
#              mediante teclado (Enter) y ratón (doble clic).

import tkinter as tk
from tkinter import ttk, messagebox

from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    """
    Clase principal de la interfaz gráfica del sistema de lista de tareas.
    Recibe el servicio mediante inyección de dependencias.
    Gestiona el ciclo completo: agregar, completar y eliminar tareas,
    con feedback visual inmediato en el Treeview.
    """

    # Etiqueta visual que se antepone a las tareas completadas
    ETIQUETA_COMPLETADA: str = ""

    def __init__(self, root: tk.Tk, servicio: TareaServicio) -> None:
        """
        Constructor: configura la ventana, inyecta el servicio y
        construye todos los componentes de la interfaz.

        Parámetros:
            root     (tk.Tk)          : Ventana raíz de Tkinter.
            servicio (TareaServicio)  : Servicio CRUD inyectado desde main.
        """
        # Referencia a la ventana raíz
        self.__root: tk.Tk = root

        # Servicio de lógica de negocio inyectado
        self.__servicio: TareaServicio = servicio

        # Mapeo interno: iid del Treeview → id_tarea del servicio
        # Permite recuperar el ID real al seleccionar una fila
        self.__mapa_iid_a_id: dict[str, int] = {}

        # ── Configuración de la ventana principal ──────────────────────
        self.__root.title("Lista de Tareas · TS14")
        self.__root.geometry("700x530")
        self.__root.resizable(False, False)
        self.__root.configure(bg="#ffffff")

        # ── Construcción de secciones ──────────────────────────────────
        self.__construir_encabezado()
        self.__construir_formulario()
        self.__construir_botones()
        self.__construir_tabla()
        self.__construir_pie()

    # ------------------------------------------------------------------
    # Encabezado
    # ------------------------------------------------------------------
    def __construir_encabezado(self) -> None:
        """
        Muestra el banner superior con el título de la app y los datos
        del autor. Usa colores contrastantes para destacarlo visualmente.
        """
        frame: tk.Frame = tk.Frame(self.__root, bg="#ffffff", pady=10)
        frame.pack(fill="x")

        tk.Label(
            frame,
            text="Lista de Tareas – To-Do App",
            font=("Consolas", 15, "bold"),
            fg="#000000",
            bg="#ffffff"
        ).pack()

        tk.Label(
            frame,
            text="TS14 · Programación Orientada a Objetos · Miguel Cahuasqui",
            font=("Consolas", 8),
            fg="#555555",
            bg="#ffffff"
        ).pack()

    # ------------------------------------------------------------------
    # Formulario de entrada
    # ------------------------------------------------------------------
    def __construir_formulario(self) -> None:
        """
        Construye el campo Entry donde el usuario escribe la descripción
        de la nueva tarea. Vincula el evento de teclado <Return> para
        permitir agregar tareas presionando Enter, sin necesidad del botón.

        Evento .bind() implementado:
            <Return> → llama a __accion_agregar cuando se presiona Enter.
        """
        frame: tk.Frame = tk.Frame(self.__root, bg="#ffffff", pady=12)
        frame.pack(fill="x", padx=20)

        tk.Label(
            frame,
            text="Nueva tarea:",
            font=("Consolas", 10, "bold"),
            fg="#000000",
            bg="#ffffff"
        ).pack(side="left", padx=(0, 8))

        # Variable de control vinculada al campo Entry
        self.__var_descripcion: tk.StringVar = tk.StringVar()

        # Campo de texto principal para ingresar la descripción
        self.__entry_tarea: tk.Entry = tk.Entry(
            frame,
            textvariable=self.__var_descripcion,
            font=("Consolas", 11),
            width=42,
            bg="#f8f9fa",
            fg="#000000",
            insertbackground="#000000",
            relief="solid",
            bd=1
        )
        self.__entry_tarea.pack(side="left", padx=(0, 10))

        # ── Evento de TECLADO: agregar con la tecla Enter ──────────────
        # .bind('<Return>', ...) vincula el evento de pulsar Enter al método
        self.__entry_tarea.bind("<Return>", self.__evento_enter)

        # Colocar el foco en el campo al iniciar la aplicación
        self.__entry_tarea.focus_set()

    # ------------------------------------------------------------------
    # Botones de acción
    # ------------------------------------------------------------------
    def __construir_botones(self) -> None:
        """
        Crea el panel con los tres botones principales:
        'Añadir Tarea', 'Marcar Completada' y 'Eliminar'.
        Cada botón usa command= para conectarse a su manejador.
        """
        frame: tk.Frame = tk.Frame(self.__root, bg="#ffffff")
        frame.pack(pady=6)

        # Configuración: (texto, color de fondo, manejador)
        botones: list[tuple[str, str, object]] = [
            ("Añadir Tarea",       "#000000", self.__accion_agregar),
            ("Marcar Completada",  "#000000", self.__accion_completar),
            ("Eliminar",           "#000000", self.__accion_eliminar),
        ]

        for texto, color, comando in botones:
            tk.Button(
                frame,
                text=texto,
                command=comando,
                font=("Consolas", 10, "bold"),
                bg=color,
                fg="#ffffff",
                activebackground="#333333",
                activeforeground="#ffffff",
                relief="flat",
                padx=14,
                pady=8,
                cursor="hand2"
            ).pack(side="left", padx=8)

    # ------------------------------------------------------------------
    # Tabla Treeview
    # ------------------------------------------------------------------
    def __construir_tabla(self) -> None:
        """
        Construye el componente ttk.Treeview para visualizar las tareas.
        Aplica estilos diferenciados para filas pendientes y completadas.
        Vincula el evento de ratón <Double-1> (doble clic) sobre una fila
        para marcar la tarea como completada sin usar el botón.

        Evento .bind() implementado:
            <Double-1> → llama a __evento_doble_clic al hacer doble clic.
        """
        frame: tk.LabelFrame = tk.LabelFrame(
            self.__root,
            text=" Mis Tareas ",
            font=("Consolas", 10, "bold"),
            fg="#000000",
            bg="#ffffff",
            bd=1,
            relief="solid",
            padx=10,
            pady=8
        )
        frame.pack(fill="both", expand=True, padx=20, pady=(0, 5))

        # ── Estilos del Treeview ───────────────────────────────────────
        style: ttk.Style = ttk.Style()
        style.theme_use("clam")

        # Estilo base de la tabla
        style.configure(
            "Tareas.Treeview",
            background="#ffffff",
            foreground="#000000",
            rowheight=28,
            fieldbackground="#ffffff",
            font=("Consolas", 10)
        )
        style.configure(
            "Tareas.Treeview.Heading",
            background="#000000",
            foreground="#ffffff",
            font=("Consolas", 10, "bold")
        )
        style.map("Tareas.Treeview", background=[("selected", "#e0e0e0")], foreground=[("selected", "#000000")])

        # Columnas del Treeview
        columnas: tuple[str, ...] = ("id", "descripcion", "estado")

        self.__tabla: ttk.Treeview = ttk.Treeview(
            frame,
            columns=columnas,
            show="headings",
            style="Tareas.Treeview"
        )

        # Definición de encabezados y anchos
        self.__tabla.heading("id",          text="#")
        self.__tabla.heading("descripcion", text="Descripción de la Tarea")
        self.__tabla.heading("estado",      text="Estado")

        self.__tabla.column("id",          width=45,  anchor="center")
        self.__tabla.column("descripcion", width=450, anchor="w")
        self.__tabla.column("estado",      width=130, anchor="center")

        # ── Tag visual para tareas completadas (texto gris + [Hecho]) ──
        # El tag 'completada' cambia el color del texto a gris opaco
        self.__tabla.tag_configure("completada", foreground="#aaaaaa")

        # ── Evento de RATÓN: doble clic para marcar completada ─────────
        # .bind('<Double-1>', ...) captura el doble clic del botón izquierdo
        self.__tabla.bind("<Double-1>", self.__evento_doble_clic)

        # Barra de desplazamiento vertical
        scrollbar: ttk.Scrollbar = ttk.Scrollbar(
            frame, orient="vertical", command=self.__tabla.yview
        )
        self.__tabla.configure(yscrollcommand=scrollbar.set)

        self.__tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # ------------------------------------------------------------------
    # Pie de página informativo
    # ------------------------------------------------------------------
    def __construir_pie(self) -> None:
        """
        Muestra una barra de ayuda en la parte inferior que recuerda
        al usuario los atajos de eventos disponibles (Enter y doble clic).
        """
        frame: tk.Frame = tk.Frame(self.__root, bg="#ffffff", pady=5)
        frame.pack(fill="x")

        tk.Label(
            frame,
            text="Enter = Añadir tarea rápido   |   Doble clic = Marcar completada",
            font=("Consolas", 8),
            fg="#888888",
            bg="#ffffff"
        ).pack()

    # ==================================================================
    # MANEJADORES DE EVENTOS
    # ==================================================================

    def __evento_enter(self, event: tk.Event) -> None:
        """
        Manejador del evento de teclado <Return> (tecla Enter).
        Vinculado con .bind('<Return>') al campo Entry del formulario.
        Permite agregar una tarea rápidamente sin usar el botón.

        Parámetros:
            event (tk.Event): Objeto del evento generado por Tkinter.
                              Contiene información del teclado (no se usa aquí,
                              pero es requerido por la firma de .bind()).
        """
        # Delegar directamente a la acción de agregar
        self.__accion_agregar()

    def __evento_doble_clic(self, event: tk.Event) -> None:
        """
        Manejador del evento de ratón <Double-1> (doble clic izquierdo).
        Vinculado con .bind('<Double-1>') al Treeview de tareas.
        Permite marcar una tarea como completada sin pulsar el botón.

        Parámetros:
            event (tk.Event): Objeto del evento del ratón. Contiene la
                              posición del clic (event.x, event.y),
                              aunque no se necesita en este manejador.
        """
        # Delegar directamente a la acción de completar
        self.__accion_completar()

    # ==================================================================
    # ACCIONES DE LOS BOTONES
    # ==================================================================

    def __accion_agregar(self) -> None:
        """
        Maneja el botón 'Añadir Tarea' y el evento <Return>.
        Lee la descripción del Entry, la pasa al servicio y actualiza
        la tabla. Limpia el campo tras cada registro exitoso.
        """
        descripcion: str = self.__var_descripcion.get().strip()

        # Delegar al servicio y capturar el resultado
        exito: bool
        mensaje: str
        exito, mensaje = self.__servicio.agregar(descripcion)

        if exito:
            self.__var_descripcion.set("")   # Limpiar el campo Entry
            self.__actualizar_tabla()         # Refrescar la vista
            self.__entry_tarea.focus_set()    # Devolver el foco al campo
        else:
            messagebox.showwarning("Campo Vacío", mensaje)

    def __accion_completar(self) -> None:
        """
        Maneja el botón 'Marcar Completada' y el evento <Double-1>.
        Recupera el ID real de la tarea seleccionada desde el mapa interno
        y delega la operación al servicio. Aplica el tag visual 'completada'.
        """
        seleccion: tuple = self.__tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Sin Selección",
                "Selecciona una tarea de la lista para marcarla como completada.\n"
                "También puedes hacer doble clic sobre ella."
            )
            return

        # Obtener el iid del Treeview y recuperar el id_tarea real
        iid: str = seleccion[0]
        id_tarea: int = self.__mapa_iid_a_id.get(iid, -1)

        exito: bool
        mensaje: str
        exito, mensaje = self.__servicio.completar(id_tarea)

        if exito:
            self.__actualizar_tabla()
        else:
            messagebox.showinfo("Aviso", mensaje)

    def __accion_eliminar(self) -> None:
        """
        Maneja el botón 'Eliminar'.
        Solicita confirmación antes de eliminar la tarea seleccionada
        y refresca la tabla tras la operación.
        """
        seleccion: tuple = self.__tabla.selection()

        if not seleccion:
            messagebox.showwarning(
                "Sin Selección",
                "Selecciona una tarea de la lista para eliminarla."
            )
            return

        # Recuperar datos de la fila para mostrarlos en la confirmación
        iid: str = seleccion[0]
        id_tarea: int = self.__mapa_iid_a_id.get(iid, -1)
        item: dict = self.__tabla.item(iid)
        descripcion_visible: str = item["values"][1]

        confirmar: bool = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Eliminar la tarea:\n'{descripcion_visible}'?"
        )

        if not confirmar:
            return

        exito: bool
        mensaje: str
        exito, mensaje = self.__servicio.eliminar(id_tarea)

        if exito:
            self.__actualizar_tabla()
        else:
            messagebox.showerror("Error", mensaje)

    # ==================================================================
    # Método interno: Refrescar la tabla
    # ==================================================================
    def __actualizar_tabla(self) -> None:
        """
        Borra todas las filas del Treeview y las reconstruye desde el
        servicio. Aplica el tag visual 'completada' a las filas que
        tengan estado_completado == True (texto en gris + etiqueta [Hecho]).
        También reconstruye el mapa iid → id_tarea para mantener coherencia.
        """
        # Limpiar filas anteriores y el mapa de IDs
        for fila in self.__tabla.get_children():
            self.__tabla.delete(fila)
        self.__mapa_iid_a_id.clear()

        # Recargar desde el servicio
        from modelos.tarea import Tarea
        tarea: Tarea
        for tarea in self.__servicio.listar():

            # Determinar texto y tag según estado
            if tarea.estado_completado:
                texto_estado: str = "Completada"
                descripcion_visual: str = self.ETIQUETA_COMPLETADA + tarea.descripcion
                tags: tuple = ("completada",)
            else:
                texto_estado = "Pendiente"
                descripcion_visual = tarea.descripcion
                tags = ()

            # Insertar fila en el Treeview y registrar en el mapa
            iid: str = self.__tabla.insert(
                "",
                "end",
                values=(tarea.id_tarea, descripcion_visual, texto_estado),
                tags=tags
            )
            # Guardar la correspondencia iid → id real
            self.__mapa_iid_a_id[iid] = tarea.id_tarea