import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
import uuid
from tkinter.font import Font
# Importar el nuevo módulo CIS
from cis_controls import CISControlsApp

class SecurityObjectiveApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Seguridad ISO 27001:2022")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f0f0")
        
        # Crear notebook (pestañas)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Crear frames para cada pestaña
        self.objectives_frame = tk.Frame(self.notebook, bg="#f0f0f0")
        self.cis_frame = tk.Frame(self.notebook, bg="#f0f0f0")
        
        # Añadir pestañas al notebook
        self.notebook.add(self.objectives_frame, text="Objetivos de Seguridad")
        self.notebook.add(self.cis_frame, text="Controles CIS")
        
        # Establecer el frame de objetivos como el root para los widgets existentes
        self.content_frame = self.objectives_frame
        
        # Datos de objetivos de seguridad con ANS y estado
        self.objectives = [
            {
                "id": 1,
                "objective": "Garantizar la confidencialidad de la información de clientes y proveedores",
                "alignment": "Confidencialidad",
                "controls": "A.5.15 Control de acceso basado en identidad, A.8.12 Cifrado de la información",
                "status": "Cumplido",
                "ans": "Información protegida con controles de acceso y cifrado (>99% efectividad)"
            },
            {
                "id": 2,
                "objective": "Asegurar la integridad de los sistemas y equipos de diagnóstico automotriz",
                "alignment": "Integridad",
                "controls": "A.8.23 Gestión de la configuración, A.5.36 Seguridad de los servicios TIC",
                "status": "Incumplido",
                "ans": "Sistemas de diagnóstico con integridad verificada (objetivo >98%, actual 95%)"
            },
            {
                "id": 3,
                "objective": "Fortalecer la disponibilidad de los servicios y procesos críticos del taller",
                "alignment": "Disponibilidad",
                "controls": "A.5.29 Planificación de la continuidad, A.5.30 Preparación para desastres",
                "status": "Cumplido",
                "ans": "Servicios críticos con disponibilidad >99.5% según lo requerido"
            },
            {
                "id": 4,
                "objective": "Proteger la infraestructura física y los activos críticos",
                "alignment": "Confidencialidad, Integridad y Disponibilidad",
                "controls": "A.7.4 Seguridad física y ambiental, A.7.10 Seguridad de equipos",
                "status": "Cumplido",
                "ans": "Controles físicos implementados según estándares (100% cobertura)"
            },
            {
                "id": 5,
                "objective": "Reducir la exposición a incidentes de seguridad humanos",
                "alignment": "Confidencialidad e Integridad",
                "controls": "A.6.3 Concienciación, educación y formación en seguridad",
                "status": "Incumplido",
                "ans": "Personal capacitado en seguridad (objetivo 100%, actual 85%)"
            },
            {
                "id": 6,
                "objective": "Optimizar la gestión documental y trazabilidad de la información",
                "alignment": "Confidencialidad e Integridad",
                "controls": "A.5.32 Gestión de la información documentada, A.5.33 Retención de la información",
                "status": "Cumplido",
                "ans": "Documentación técnica con trazabilidad completa (>98% disponibilidad)"
            },
            {
                "id": 7,
                "objective": "Implementar un sistema de monitoreo y respuesta ante incidentes",
                "alignment": "Disponibilidad e Integridad",
                "controls": "A.5.25 Registro de actividades, A.5.28 Gestión de incidentes de seguridad",
                "status": "En progreso",
                "ans": "Tiempo de respuesta a incidentes (objetivo <2h, actual 3.5h)"
            }
        ]
        
        self.filename = "security_objectives.json"
        self.load_data()
        
        # Crear interfaz
        self.create_widgets()
        
    def load_data(self):
        """Cargar datos desde archivo JSON si existe"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as file:
                    self.objectives = json.load(file)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def save_data(self):
        """Guardar datos en archivo JSON"""
        try:
            # Validar que haya datos para guardar
            if not self.objectives:
                if messagebox.askyesno("Advertencia", "No hay objetivos para guardar. ¿Desea crear un archivo vacío?"):
                    pass
                else:
                    return
            
            # Confirmar sobrescritura si el archivo existe
            if os.path.exists(self.filename):
                if not messagebox.askyesno("Confirmar", f"El archivo {self.filename} ya existe. ¿Desea sobrescribirlo?"):
                    # Si el usuario no quiere sobrescribir, ofrecer guardar con otro nombre
                    new_file = filedialog.asksaveasfilename(
                        defaultextension=".json",
                        filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                        title="Guardar como"
                    )
                    if not new_file:
                        return  # Usuario canceló
                    self.filename = new_file
            
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.objectives, file, ensure_ascii=False, indent=2)
            
            messagebox.showinfo("Éxito", f"Datos guardados correctamente en {self.filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar datos: {str(e)}")
    
    def create_widgets(self):
        # Definir fuentes personalizadas
        self.title_font = Font(family="Segoe UI", size=18, weight="bold")
        self.subtitle_font = Font(family="Segoe UI", size=12)
        self.button_font = Font(family="Segoe UI", size=10)
        self.label_font = Font(family="Segoe UI", size=10)
        
        # Colores de la aplicación
        self.bg_color = "#f5f5f7"  # Fondo principal más suave
        self.accent_color = "#0078d7"  # Azul Microsoft
        self.success_color = "#107C10"  # Verde Microsoft
        self.warning_color = "#d83b01"  # Naranja Microsoft
        self.danger_color = "#e81123"  # Rojo Microsoft
        self.secondary_color = "#5c2d91"  # Morado Microsoft
        
        # Configurar el color de fondo de la ventana principal
        self.root.configure(bg=self.bg_color)
        
        # Frame principal con bordes redondeados y sombra (simulada)
        main_frame = tk.Frame(self.content_frame, bg=self.bg_color, bd=0)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título con estilo moderno
        self.title_frame = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        self.title_frame.pack(fill=tk.X, pady=10)
        
        # Línea decorativa superior
        separator_top = ttk.Separator(self.title_frame, orient="horizontal")
        separator_top.pack(fill=tk.X, pady=5)
        
        title_label = tk.Label(
            self.title_frame, 
            text="Objetivos Específicos de la Política de Seguridad", 
            font=self.title_font,
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(
            self.title_frame, 
            text="Alineados al modelo CIA y a ISO 27001:2022", 
            font=self.subtitle_font,
            bg=self.bg_color,
            fg="#555555"
        )
        subtitle_label.pack(pady=(0, 10))
        
        # Línea decorativa inferior
        separator_bottom = ttk.Separator(self.title_frame, orient="horizontal")
        separator_bottom.pack(fill=tk.X, pady=5)
        
        # Frame para alertas de incumplimiento con estilo moderno
        self.alert_frame = tk.Frame(main_frame, bg=self.bg_color, padx=0, pady=0)
        self.alert_frame.pack(fill=tk.X, pady=10)
        self.alert_frame.pack_forget()  # Inicialmente oculto
        
        # Contenedor interno con bordes redondeados (simulados con color de fondo)
        alert_inner_frame = tk.Frame(self.alert_frame, bg="#FFF4E5", padx=15, pady=15, bd=1, relief=tk.GROOVE)
        alert_inner_frame.pack(fill=tk.X, expand=True)
        
        # Icono de alerta
        alert_icon_label = tk.Label(
            alert_inner_frame,
            text="⚠️",
            font=("Segoe UI", 16),
            bg="#FFF4E5",
            fg=self.warning_color
        )
        alert_icon_label.pack(side=tk.LEFT, padx=(0, 10))
        
        # Texto de alerta
        self.alert_label = tk.Label(
            alert_inner_frame,
            text="Hay objetivos de seguridad que no están siendo cumplidos",
            font=("Segoe UI", 11, "bold"),
            fg=self.warning_color,
            bg="#FFF4E5",
            justify=tk.LEFT,
            wraplength=700
        )
        self.alert_label.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Botón de ver detalles con estilo moderno
        view_details_button = tk.Button(
            alert_inner_frame,
            text="Ver Detalles",
            command=self.show_noncompliant_objectives,
            font=("Segoe UI", 10),
            bg=self.warning_color,
            fg="white",
            padx=15,
            pady=5,
            bd=0,
            cursor="hand2",
            activebackground="#c43e00",
            activeforeground="white"
        )
        view_details_button.pack(side=tk.RIGHT, padx=10)
        
        # Panel de botones de acción con estilo moderno
        button_panel = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        button_panel.pack(fill=tk.X, pady=15)
        
        # Contenedor para los botones con efecto de tarjeta
        button_card = tk.Frame(button_panel, bg="white", bd=1, relief=tk.GROOVE, padx=15, pady=15)
        button_card.pack(fill=tk.X)
        
        # Título del panel de acciones
        action_title = tk.Label(
            button_card,
            text="Acciones Disponibles",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=self.accent_color
        )
        action_title.pack(anchor="w", pady=(0, 10))
        
        # Frame para los botones
        button_frame = tk.Frame(button_card, bg="white")
        button_frame.pack(fill=tk.X)
        
        # Estilo común para todos los botones
        button_style = {
            "font": ("Segoe UI", 10),
            "fg": "white",
            "padx": 15,
            "pady": 8,
            "bd": 0,
            "cursor": "hand2",
            "width": 20,
            "relief": tk.FLAT
        }
        
        # Botón Añadir Objetivo
        add_button = tk.Button(
            button_frame, 
            text="✚ Añadir Objetivo", 
            command=self.add_objective,
            bg=self.success_color,
            activebackground="#096409",
            activeforeground="white",
            **button_style
        )
        add_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Botón Guardar Cambios
        save_button = tk.Button(
            button_frame, 
            text="💾 Guardar Cambios", 
            command=self.save_data,
            bg=self.accent_color,
            activebackground="#005a9e",
            activeforeground="white",
            **button_style
        )
        save_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Botón Exportar a CSV
        export_button = tk.Button(
            button_frame, 
            text="📤 Exportar a CSV", 
            command=self.export_to_csv,
            bg=self.warning_color,
            activebackground="#b33301",
            activeforeground="white",
            **button_style
        )
        export_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Botón Importar JSON
        import_button = tk.Button(
            button_frame, 
            text="📥 Importar JSON", 
            command=self.import_data,
            bg=self.secondary_color,
            activebackground="#4a2376",
            activeforeground="white",
            **button_style
        )
        import_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Botón Verificar Cumplimiento ANS
        check_ans_button = tk.Button(
            button_frame, 
            text="🔍 Verificar Cumplimiento", 
            command=self.check_ans_compliance,
            bg=self.danger_color,
            activebackground="#c50f1f",
            activeforeground="white",
            **button_style
        )
        check_ans_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Panel de filtros con estilo moderno
        filter_panel = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        filter_panel.pack(fill=tk.X, pady=10)
        
        # Contenedor para los filtros con efecto de tarjeta
        filter_card = tk.Frame(filter_panel, bg="white", bd=1, relief=tk.GROOVE, padx=15, pady=15)
        filter_card.pack(fill=tk.X)
        
        # Título del panel de filtros
        filter_title = tk.Label(
            filter_card,
            text="Filtrar por Alineación CIA",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=self.accent_color
        )
        filter_title.pack(anchor="w", pady=(0, 10))
        
        # Frame para los filtros
        filter_frame = tk.Frame(filter_card, bg="white")
        filter_frame.pack(fill=tk.X)
        
        # Variables para filtros
        self.filter_conf = tk.BooleanVar(value=True)
        self.filter_int = tk.BooleanVar(value=True)
        self.filter_avail = tk.BooleanVar(value=True)
        
        # Estilo común para los checkboxes
        checkbox_style = {
            "font": ("Segoe UI", 10),
            "bg": "white",
            "activebackground": "white",
            "selectcolor": "#e6f2ff",  # Color de fondo cuando está seleccionado
            "cursor": "hand2"
        }
        
        # Checkboxes para filtros con iconos
        conf_check = tk.Checkbutton(
            filter_frame, 
            text="🔒 Confidencialidad", 
            variable=self.filter_conf, 
            command=self.apply_filters,
            **checkbox_style
        )
        conf_check.pack(side=tk.LEFT, padx=20, pady=5)
        
        int_check = tk.Checkbutton(
            filter_frame, 
            text="✓ Integridad", 
            variable=self.filter_int, 
            command=self.apply_filters,
            **checkbox_style
        )
        int_check.pack(side=tk.LEFT, padx=20, pady=5)
        
        avail_check = tk.Checkbutton(
            filter_frame, 
            text="⚡ Disponibilidad", 
            variable=self.filter_avail, 
            command=self.apply_filters,
            **checkbox_style
        )
        avail_check.pack(side=tk.LEFT, padx=20, pady=5)
        
        # Botón para mostrar todos con estilo moderno
        reset_button = tk.Button(
            filter_frame, 
            text="🔄 Mostrar Todos", 
            command=self.reset_filters,
            font=("Segoe UI", 10),
            bg="#607D8B",
            fg="white",
            padx=15,
            pady=5,
            bd=0,
            cursor="hand2",
            activebackground="#455a64",
            activeforeground="white"
        )
        reset_button.pack(side=tk.RIGHT, padx=20, pady=5)
        
        # Panel de tabla de objetivos con estilo moderno
        table_panel = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        table_panel.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Contenedor para la tabla con efecto de tarjeta
        table_card = tk.Frame(table_panel, bg="white", bd=1, relief=tk.GROOVE)
        table_card.pack(fill=tk.BOTH, expand=True)
        
        # Título de la tabla
        table_header = tk.Frame(table_card, bg=self.accent_color, padx=15, pady=10)
        table_header.pack(fill=tk.X)
        
        table_title = tk.Label(
            table_header,
            text="Objetivos de Seguridad",
            font=("Segoe UI", 12, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        table_title.pack(anchor="w")
        
        # Frame para la tabla
        table_frame = tk.Frame(table_card, bg="white", padx=15, pady=15)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar con estilo moderno
        scrollbar = tk.Scrollbar(table_frame, width=16)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Estilo para la tabla
        style = ttk.Style()
        style.theme_use("clam")
        
        # Configurar estilo de encabezados
        style.configure(
            "Treeview.Heading",
            background=self.bg_color,
            foreground="#333333",
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )
        
        # Configurar estilo de filas
        style.configure(
            "Treeview",
            background="white",
            foreground="#333333",
            font=("Segoe UI", 10),
            rowheight=30,
            fieldbackground="white"
        )
        
        # Eliminar bordes
        style.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        
        # Treeview para mostrar los datos en forma de tabla
        columns = ("id", "objective", "alignment", "controls", "actions")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", yscrollcommand=scrollbar.set)
        
        # Configurar columnas
        self.tree.heading("id", text="ID")
        self.tree.heading("objective", text="Objetivo")
        self.tree.heading("alignment", text="Alineación CIA")
        self.tree.heading("controls", text="Controles ISO 27001:2022")
        self.tree.heading("actions", text="Acciones")
        
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("objective", width=400)
        self.tree.column("alignment", width=150, anchor=tk.CENTER)
        self.tree.column("controls", width=400)
        self.tree.column("actions", width=150, anchor=tk.CENTER)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Cargar datos en la tabla
        self.refresh_table()
        
        # Vincular eventos
        self.tree.bind("<Double-1>", self.on_item_double_click)
    
    def refresh_table(self, highlight_noncompliant=False):
        """Actualizar la tabla con los datos actuales"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Contador para objetivos mostrados
        shown_count = 0
        total_count = len(self.objectives)
        
        # Insertar datos aplicando filtros
        for obj in self.objectives:
            # Aplicar filtros de alineación CIA
            show_item = self.should_show_item(obj)
            
            if show_item:
                shown_count += 1
                item_id = self.tree.insert(
                    "", 
                    tk.END, 
                    values=(
                        obj["id"], 
                        obj["objective"], 
                        obj["alignment"], 
                        obj["controls"], 
                        "Editar | Eliminar"
                    )
                )
                
                # Determinar la etiqueta a aplicar
                tag = None
                
                # Si estamos resaltando objetivos no cumplidos, priorizar ese estado
                if highlight_noncompliant and obj.get("status") in ["Incumplido", "En progreso"]:
                    if obj.get("status") == "Incumplido":
                        tag = "noncompliant"
                    else:  # En progreso
                        tag = "in_progress"
                else:
                    # Configurar etiquetas para colores según alineación
                    if "Confidencialidad" in obj["alignment"] and "Integridad" in obj["alignment"] and "Disponibilidad" in obj["alignment"]:
                        tag = "all"
                    elif "Confidencialidad" in obj["alignment"] and "Integridad" in obj["alignment"]:
                        tag = "conf_int"
                    elif "Confidencialidad" in obj["alignment"] and "Disponibilidad" in obj["alignment"]:
                        tag = "conf_avail"
                    elif "Integridad" in obj["alignment"] and "Disponibilidad" in obj["alignment"]:
                        tag = "int_avail"
                    elif "Confidencialidad" in obj["alignment"]:
                        tag = "confidentiality"
                    elif "Integridad" in obj["alignment"]:
                        tag = "integrity"
                    elif "Disponibilidad" in obj["alignment"]:
                        tag = "availability"
                
                # Aplicar la etiqueta
                if tag:
                    self.tree.item(item_id, tags=(tag,))
        
        # Configurar colores para las etiquetas
        self.tree.tag_configure("confidentiality", background="#ffecb3")
        self.tree.tag_configure("integrity", background="#c8e6c9")
        self.tree.tag_configure("availability", background="#bbdefb")
        self.tree.tag_configure("all", background="#e1bee7")
        self.tree.tag_configure("conf_int", background="#fff59d")
        self.tree.tag_configure("conf_avail", background="#ffcc80")
        self.tree.tag_configure("int_avail", background="#81d4fa")
        self.tree.tag_configure("noncompliant", background="#ffcdd2")
        self.tree.tag_configure("in_progress", background="#fff9c4")
        
        # Actualizar etiqueta de estado con el conteo de objetivos mostrados
        if hasattr(self, 'status_label'):
            self.status_label.config(text=f"Mostrando {shown_count} de {total_count} objetivos")
        else:
            self.status_label = tk.Label(
                self.root, 
                text=f"Mostrando {shown_count} de {total_count} objetivos",
                bg="#f0f0f0",
                font=("Arial", 9),
                anchor="e"
            )
            self.status_label.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=5)
        
    def should_show_item(self, obj):
        """Determinar si un objetivo debe mostrarse según los filtros"""
        # Verificar si el objetivo cumple con los filtros de alineación CIA
        has_conf = "Confidencialidad" in obj["alignment"]
        has_int = "Integridad" in obj["alignment"]
        has_avail = "Disponibilidad" in obj["alignment"]
        
        # Mostrar el objetivo si al menos uno de los filtros seleccionados está presente
        return (has_conf and self.filter_conf.get()) or \
               (has_int and self.filter_int.get()) or \
               (has_avail and self.filter_avail.get())
    
    def apply_filters(self):
        """Aplicar filtros seleccionados"""
        self.refresh_table()
        
    def reset_filters(self):
        """Restablecer todos los filtros"""
        self.filter_conf.set(True)
        self.filter_int.set(True)
        self.filter_avail.set(True)
        self.refresh_table()
    
    def on_item_double_click(self, event):
        """Manejar doble clic en un elemento de la tabla"""
        region = self.tree.identify("region", event.x, event.y)
        if region == "cell":
            column = self.tree.identify_column(event.x)
            item = self.tree.identify_row(event.y)
            if column == "#5":  # Columna de acciones
                values = self.tree.item(item, "values")
                obj_id = int(values[0])
                
                # Determinar si se hizo clic en Editar o Eliminar
                if event.x > self.tree.column("actions", "width") // 2 + self.tree.column("id", "width") + self.tree.column("objective", "width") + self.tree.column("alignment", "width") + self.tree.column("controls", "width"):
                    self.delete_objective(obj_id)
                else:
                    self.edit_objective(obj_id)
    
    def add_objective(self):
        """Abrir ventana para añadir un nuevo objetivo"""
        self.open_objective_dialog()
    
    def edit_objective(self, obj_id):
        """Abrir ventana para editar un objetivo existente"""
        objective = next((obj for obj in self.objectives if obj["id"] == obj_id), None)
        if objective:
            self.open_objective_dialog(objective)
    
    def delete_objective(self, obj_id):
        """Eliminar un objetivo"""
        # Encontrar el objetivo para mostrar información específica
        objective = next((obj for obj in self.objectives if obj["id"] == obj_id), None)
        
        if not objective:
            messagebox.showerror("Error", "No se encontró el objetivo a eliminar")
            return
        
        # Mostrar mensaje de confirmación con detalles del objetivo
        confirm_message = f"¿Está seguro de que desea eliminar el siguiente objetivo?\n\nID: {objective['id']}\nObjetivo: {objective['objective'][:50]}...\nAlineación: {objective['alignment']}"
        
        confirm = messagebox.askyesno("Confirmar eliminación", confirm_message)
        if confirm:
            self.objectives = [obj for obj in self.objectives if obj["id"] != obj_id]
            self.refresh_table()
            messagebox.showinfo("Éxito", "Objetivo eliminado correctamente")
    
    def open_objective_dialog(self, objective=None):
        """Abrir diálogo para añadir o editar un objetivo"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Editar Objetivo" if objective else "Añadir Objetivo")
        dialog.geometry("650x700")
        dialog.configure(bg=self.bg_color)
        dialog.grab_set()  # Modal
        
        # Título del diálogo con estilo moderno
        title_frame = tk.Frame(dialog, bg=self.accent_color, padx=20, pady=15)
        title_frame.pack(fill=tk.X)
        
        dialog_title = tk.Label(
            title_frame,
            text="✏️ " + ("Editar Objetivo" if objective else "Añadir Objetivo"),
            font=("Segoe UI", 14, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        dialog_title.pack(anchor="w")
        
        # Frame principal con efecto de tarjeta
        main_card = tk.Frame(dialog, bg="white", bd=1, relief=tk.GROOVE)
        main_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Frame interno para el contenido
        frame = tk.Frame(main_card, bg="white", padx=20, pady=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Estilo común para etiquetas
        label_style = {
            "bg": "white",
            "anchor": "w",
            "font": ("Segoe UI", 11, "bold"),
            "fg": "#333333"
        }
        
        # Estilo común para campos de texto
        text_style = {
            "relief": tk.SOLID,
            "bd": 1,
            "padx": 8,
            "pady": 8,
            "font": ("Segoe UI", 10),
            "wrap": tk.WORD
        }
        
        # Estilo para etiquetas de ayuda
        help_style = {
            "fg": "#666666",
            "bg": "white",
            "font": ("Segoe UI", 9, "italic")
        }
        
        # Campos del formulario con mejor espaciado y estilo
        tk.Label(frame, text="🎯 Objetivo:", **label_style).grid(row=0, column=0, sticky="w", pady=(0, 5))
        objective_text = tk.Text(frame, height=4, width=50, **text_style)
        objective_text.grid(row=1, column=0, columnspan=2, sticky="we", pady=(0, 15))
        
        # Etiqueta de ayuda para el objetivo
        help_obj = tk.Label(frame, text="Describa el objetivo de seguridad (mín. 10 caracteres)", **help_style)
        help_obj.grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 15))
        
        # Separador
        ttk.Separator(frame, orient="horizontal").grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)
        
        # Alineación CIA con iconos
        tk.Label(frame, text="🔄 Alineación CIA:", **label_style).grid(row=4, column=0, sticky="w", pady=(10, 5))
        alignment_frame = tk.Frame(frame, bg="white", pady=5)
        alignment_frame.grid(row=5, column=0, columnspan=2, sticky="w", pady=(0, 15))
        
        # Variables para checkboxes
        var_conf = tk.BooleanVar()
        var_int = tk.BooleanVar()
        var_avail = tk.BooleanVar()
        
        # Estilo para checkboxes
        checkbox_style = {
            "bg": "white",
            "activebackground": "white",
            "font": ("Segoe UI", 10),
            "padx": 10,
            "pady": 5,
            "cursor": "hand2"
        }
        
        tk.Checkbutton(alignment_frame, text="🔒 Confidencialidad", variable=var_conf, **checkbox_style).pack(side=tk.LEFT, padx=(0, 20))
        tk.Checkbutton(alignment_frame, text="✓ Integridad", variable=var_int, **checkbox_style).pack(side=tk.LEFT, padx=(0, 20))
        tk.Checkbutton(alignment_frame, text="⚡ Disponibilidad", variable=var_avail, **checkbox_style).pack(side=tk.LEFT)
        
        # Separador
        ttk.Separator(frame, orient="horizontal").grid(row=6, column=0, columnspan=2, sticky="ew", pady=10)
        
        # Controles ISO
        tk.Label(frame, text="📋 Controles ISO 27001:2022:", **label_style).grid(row=7, column=0, sticky="w", pady=(10, 5))
        controls_text = tk.Text(frame, height=5, width=50, **text_style)
        controls_text.grid(row=8, column=0, columnspan=2, sticky="we", pady=(0, 5))
        
        # Etiqueta de ayuda para los controles
        help_controls = tk.Label(frame, text="Formato: A.X.X Nombre del control", **help_style)
        help_controls.grid(row=9, column=0, columnspan=2, sticky="w", pady=(0, 15))
        
        # Separador
        ttk.Separator(frame, orient="horizontal").grid(row=10, column=0, columnspan=2, sticky="ew", pady=10)
        
        # Estado de cumplimiento con mejor diseño
        tk.Label(frame, text="🚦 Estado:", **label_style).grid(row=11, column=0, sticky="w", pady=(10, 5))
        status_frame = tk.Frame(frame, bg="white", pady=5)
        status_frame.grid(row=12, column=0, columnspan=2, sticky="w", pady=(0, 15))
        
        # Variable para estado
        var_status = tk.StringVar(value="Cumplido")
        
        # Estilo para radio buttons
        radio_style = {
            "bg": "white",
            "activebackground": "white",
            "font": ("Segoe UI", 10),
            "padx": 10,
            "pady": 5,
            "cursor": "hand2"
        }
        
        # Radio buttons con colores indicativos
        tk.Radiobutton(status_frame, text="✅ Cumplido", variable=var_status, value="Cumplido", **radio_style).pack(side=tk.LEFT, padx=(0, 15))
        tk.Radiobutton(status_frame, text="⏳ En progreso", variable=var_status, value="En progreso", **radio_style).pack(side=tk.LEFT, padx=(0, 15))
        tk.Radiobutton(status_frame, text="❌ Incumplido", variable=var_status, value="Incumplido", **radio_style).pack(side=tk.LEFT)
        
        # Separador
        ttk.Separator(frame, orient="horizontal").grid(row=13, column=0, columnspan=2, sticky="ew", pady=10)
        
        # ANS (Acuerdo de Nivel de Servicio)
        tk.Label(frame, text="⏱️ ANS Requerido:", **label_style).grid(row=14, column=0, sticky="w", pady=(10, 5))
        ans_text = tk.Text(frame, height=3, width=50, **text_style)
        ans_text.grid(row=15, column=0, columnspan=2, sticky="we", pady=(0, 5))
        
        # Etiqueta de ayuda para ANS
        help_ans = tk.Label(frame, text="Describa el nivel de servicio requerido y métricas de cumplimiento", **help_style)
        help_ans.grid(row=16, column=0, columnspan=2, sticky="w", pady=(0, 15))
        
        # Separador final
        ttk.Separator(frame, orient="horizontal").grid(row=17, column=0, columnspan=2, sticky="ew", pady=10)
        
        # Panel de botones con estilo moderno
        button_panel = tk.Frame(dialog, bg=self.bg_color, padx=20, pady=15)
        button_panel.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Botones con mejor estilo
        save_button = tk.Button(
            button_panel, 
            text="💾 Guardar", 
            bg=self.success_color,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=20,
            pady=8,
            bd=0,
            cursor="hand2",
            activebackground="#096409",
            activeforeground="white",
            command=lambda: self.save_objective_dialog(
                dialog, 
                objective_text.get("1.0", tk.END).strip(),
                var_conf.get(), var_int.get(), var_avail.get(),
                controls_text.get("1.0", tk.END).strip(),
                var_status.get(),
                ans_text.get("1.0", tk.END).strip(),
                objective["id"] if objective else None
            )
        )
        save_button.pack(side=tk.RIGHT, padx=10)
        
        cancel_button = tk.Button(
            button_panel, 
            text="❌ Cancelar", 
            bg="#e0e0e0",
            fg="#333333",
            font=("Segoe UI", 10),
            padx=20,
            pady=8,
            bd=0,
            cursor="hand2",
            activebackground="#cccccc",
            activeforeground="#333333",
            command=dialog.destroy
        )
        cancel_button.pack(side=tk.RIGHT, padx=10)
        
        # Si estamos editando, llenar los campos con los valores existentes
        if objective:
            objective_text.insert("1.0", objective["objective"])
            controls_text.insert("1.0", objective["controls"])
            
            # Marcar checkboxes según alineación
            var_conf.set("Confidencialidad" in objective["alignment"])
            var_int.set("Integridad" in objective["alignment"])
            var_avail.set("Disponibilidad" in objective["alignment"])
            
            # Estado y ANS
            if "status" in objective:
                var_status.set(objective["status"])
            if "ans" in objective:
                ans_text.insert("1.0", objective["ans"])
    
    def save_objective_dialog(self, dialog, objective_text, conf, integ, avail, controls_text, status, ans, obj_id=None):
        """Guardar los datos del diálogo"""
        # Validar campos
        errors = []
        
        # Validar objetivo
        if not objective_text:
            errors.append("El campo 'Objetivo' es obligatorio")
        elif len(objective_text) < 10:
            errors.append("El objetivo debe tener al menos 10 caracteres")
        
        # Validar controles
        if not controls_text:
            errors.append("El campo 'Controles' es obligatorio")
        elif not any(x in controls_text for x in ["A.", "ISO"]):
            errors.append("Los controles deben hacer referencia a la norma ISO 27001 (formato A.X.X)")
        
        # Validar alineación
        if not (conf or integ or avail):
            errors.append("Debe seleccionar al menos una alineación CIA (Confidencialidad, Integridad o Disponibilidad)")
        
        # Mostrar errores si existen
        if errors:
            messagebox.showerror("Error de validación", "\n\n".join(errors))
            return
        
        # Construir alineación
        alignment_parts = []
        if conf:
            alignment_parts.append("Confidencialidad")
        if integ:
            alignment_parts.append("Integridad")
        if avail:
            alignment_parts.append("Disponibilidad")
        
        alignment = ", ".join(alignment_parts) if len(alignment_parts) > 1 else alignment_parts[0]
        
        # Crear o actualizar objetivo
        if obj_id is None:  # Nuevo objetivo
            new_id = max([obj["id"] for obj in self.objectives], default=0) + 1
            new_objective = {
                "id": new_id,
                "objective": objective_text,
                "alignment": alignment,
                "controls": controls_text,
                "status": status,
                "ans": ans
            }
            self.objectives.append(new_objective)
        else:  # Actualizar objetivo existente
            for obj in self.objectives:
                if obj["id"] == obj_id:
                    obj["objective"] = objective_text
                    obj["alignment"] = alignment
                    obj["controls"] = controls_text
                    obj["status"] = status
                    obj["ans"] = ans
                    break
        
        # Actualizar tabla y cerrar diálogo
        self.refresh_table()
        dialog.destroy()
    
    def export_to_csv(self):
        """Exportar datos a un archivo CSV"""
        try:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                title="Guardar como CSV"
            )
            
            if not file_path:
                return  # Usuario canceló
            
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                # Escribir encabezados
                writer.writerow(["ID", "Objetivo", "Alineación CIA", "Controles ISO 27001:2022"])
                
                # Escribir datos
                for obj in self.objectives:
                    writer.writerow([obj["id"], obj["objective"], obj["alignment"], obj["controls"]])
                
            messagebox.showinfo("Éxito", f"Datos exportados correctamente a {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar datos: {str(e)}")
    
    def import_data(self):
        """Importar datos desde un archivo JSON"""
        try:
            file_path = filedialog.askopenfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                title="Abrir archivo JSON"
            )
            
            if not file_path:
                return  # Usuario canceló
            
            with open(file_path, 'r', encoding='utf-8') as file:
                imported_data = json.load(file)
            
            # Validar estructura básica
            if not isinstance(imported_data, list):
                messagebox.showerror("Error", "El archivo no contiene una lista de objetivos válida")
                return
            
            # Validar cada objetivo
            valid_data = True
            for obj in imported_data:
                if not all(key in obj for key in ["id", "objective", "alignment", "controls"]):
                    valid_data = False
                    break
            
            if not valid_data:
                messagebox.showerror("Error", "El archivo contiene objetivos con formato inválido")
                return
            
            # Confirmar reemplazo
            confirm = messagebox.askyesno(
                "Confirmar", 
                "¿Desea reemplazar todos los objetivos actuales con los del archivo importado?"
            )
            
            if confirm:
                self.objectives = imported_data
                self.refresh_table()
                messagebox.showinfo("Éxito", "Datos importados correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"Error al importar datos: {str(e)}")

    def check_ans_compliance(self):
        """Verificar el cumplimiento de los objetivos según ANS"""
        # Contar objetivos no cumplidos
        noncompliant_objectives = [obj for obj in self.objectives if obj.get("status") == "Incumplido"]
        in_progress_objectives = [obj for obj in self.objectives if obj.get("status") == "En progreso"]
        
        if noncompliant_objectives or in_progress_objectives:
            # Mostrar alerta - corregido para evitar error de posicionamiento
            self.alert_frame.pack(fill=tk.X, pady=5, after=self.title_frame)
            
            # Actualizar texto de alerta
            alert_text = ""
            if noncompliant_objectives:
                alert_text += f"⚠️ ALERTA: {len(noncompliant_objectives)} objetivo(s) NO están siendo cumplidos"
            if in_progress_objectives:
                if alert_text:
                    alert_text += " | "
                alert_text += f"⏳ {len(in_progress_objectives)} objetivo(s) en progreso"
                
            self.alert_label.config(text=alert_text)
            
            # Resaltar objetivos no cumplidos en la tabla
            self.refresh_table(highlight_noncompliant=True)
            
            return True
        else:
            # Ocultar alerta si todos los objetivos se cumplen
            self.alert_frame.pack_forget()
            self.refresh_table(highlight_noncompliant=False)
            messagebox.showinfo("Cumplimiento ANS", "¡Todos los objetivos de seguridad están siendo cumplidos correctamente!")
            return False
    
    def show_noncompliant_objectives(self):
        """Mostrar detalles de los objetivos no cumplidos"""
        # Crear ventana de detalles
        details_window = tk.Toplevel(self.root)
        details_window.title("Objetivos No Cumplidos - Detalles")
        details_window.geometry("800x500")
        details_window.configure(bg="#f0f0f0")
        
        # Frame principal
        main_frame = tk.Frame(details_window, bg="#f0f0f0", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        tk.Label(
            main_frame, 
            text="Objetivos de Seguridad No Cumplidos", 
            font=("Arial", 14, "bold"),
            bg="#f0f0f0"
        ).pack(pady=(0, 20))
        
        # Crear frame para la tabla
        table_frame = tk.Frame(main_frame, bg="#f0f0f0")
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(table_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Crear tabla
        columns = ("id", "objective", "alignment", "status", "ans")
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", yscrollcommand=scrollbar.set)
        
        # Configurar columnas
        tree.heading("id", text="ID")
        tree.heading("objective", text="Objetivo")
        tree.heading("alignment", text="Alineación CIA")
        tree.heading("status", text="Estado")
        tree.heading("ans", text="ANS Requerido")
        
        tree.column("id", width=40, anchor=tk.CENTER)
        tree.column("objective", width=250)
        tree.column("alignment", width=120, anchor=tk.CENTER)
        tree.column("status", width=100, anchor=tk.CENTER)
        tree.column("ans", width=250)
        
        tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        # Estilo para la tabla
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 10))
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))
        
        # Insertar datos de objetivos no cumplidos
        noncompliant_objectives = [obj for obj in self.objectives if obj.get("status") in ["Incumplido", "En progreso"]]
        
        for obj in noncompliant_objectives:
            item_id = tree.insert(
                "", 
                tk.END, 
                values=(
                    obj["id"], 
                    obj["objective"], 
                    obj["alignment"], 
                    obj.get("status", "No evaluado"),
                    obj.get("ans", "No especificado")
                )
            )
            
            # Aplicar color según estado
            if obj.get("status") == "Incumplido":
                tree.item(item_id, tags=("noncompliant",))
            elif obj.get("status") == "En progreso":
                tree.item(item_id, tags=("in_progress",))
        
        # Configurar colores para las etiquetas
        tree.tag_configure("noncompliant", background="#ffcdd2")
        tree.tag_configure("in_progress", background="#fff9c4")
        
        # Botón para cerrar
        tk.Button(
            main_frame, 
            text="Cerrar", 
            command=details_window.destroy,
            bg="#f44336",
            fg="white",
            padx=20,
            pady=5
        ).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityObjectiveApp(root)
    
    # Inicializar el módulo CIS en la pestaña correspondiente
    cis_app = CISControlsApp(app.cis_frame)
    
    root.mainloop()