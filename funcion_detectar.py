import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from tkinter.font import Font

class FuncionDetectarApp:
    def __init__(self, root=None):
        # Si se proporciona una ventana raíz, usar esa, si no crear una nueva
        if root:
            self.root = root
            self.is_standalone = False
        else:
            self.root = tk.Tk()
            self.root.title("Función Detectar - Eventos de Seguridad")
            self.root.geometry("1200x800")
            self.root.configure(bg="#f5f5f7")
            self.is_standalone = True
        
        # Definir fuentes personalizadas
        self.title_font = Font(family="Segoe UI", size=18, weight="bold")
        self.subtitle_font = Font(family="Segoe UI", size=12)
        self.button_font = Font(family="Segoe UI", size=10)
        self.label_font = Font(family="Segoe UI", size=10)
        
        # Colores de la aplicación
        self.bg_color = "#f5f5f7"  # Fondo principal más suave
        self.accent_color = "#0000FF"  # Azul principal
        self.success_color = "#107C10"  # Verde Microsoft
        self.warning_color = "#d83b01"  # Naranja Microsoft
        self.danger_color = "#e81123"  # Rojo Microsoft
        self.secondary_color = "#5c2d91"  # Morado Microsoft
        
        # Datos de eventos de detección predefinidos
        self.eventos_deteccion = [
            {
                "elemento": "Objetivo",
                "descripcion": "Detectar rápidamente anomalías e incidentes con alertas tempranas.",
                "fuente_datos": "Firewall/Router",
                "ejemplo_activo": "Accesos externos",
                "tipo_evento": "Intentos de intrusión",
                "plataforma": "SIEM",
                "severidad": "P0 – Crítica",
                "ejemplo": "Ransomware detectado, fuga confirmada de datos",
                "accion_requerida": "Respuesta inmediata",
                "responsable": "TI + SGSI",
                "sla": "Confirmación ≤15 min, contención ≤1h"
            },
            {
                "elemento": "Alcance",
                "descripcion": "Incluye activos PD-001 → PD-015, sistemas TI (BD clientes, PCs, contabilidad, correo), infraestructura física (cámaras, alarmas) y servicios en la nube (correo, backups).",
                "fuente_datos": "Servidores y PCs",
                "ejemplo_activo": "PD-005, PD-011",
                "tipo_evento": "Malware, fallos de login",
                "plataforma": "SIEM/EDR",
                "severidad": "P1 – Alta",
                "ejemplo": "Accesos sospechosos, phishing detectado",
                "accion_requerida": "Mitigación urgente",
                "responsable": "TI",
                "sla": "Respuesta ≤4h"
            },
            {
                "elemento": "",
                "descripcion": "",
                "fuente_datos": "Clientes",
                "ejemplo_activo": "PD-003",
                "tipo_evento": "Transferencias sospechosas",
                "plataforma": "SIEM",
                "severidad": "P2 – Media",
                "ejemplo": "Desconexión de cámara, logs sospechosos",
                "accion_requerida": "Revisión rutinaria",
                "responsable": "TI",
                "sla": "≤24h"
            },
            {
                "elemento": "",
                "descripcion": "",
                "fuente_datos": "Correo electrónico",
                "ejemplo_activo": "PD-006",
                "tipo_evento": "Phishing, malware adjunto",
                "plataforma": "Gateway correo",
                "severidad": "P3 – Baja",
                "ejemplo": "Eventos informativos",
                "accion_requerida": "Monitoreo continuo",
                "responsable": "TI",
                "sla": "N/A"
            },
            {
                "elemento": "",
                "descripcion": "",
                "fuente_datos": "Cámaras",
                "ejemplo_activo": "PD-007",
                "tipo_evento": "Desconexión, manipulación",
                "plataforma": "SIEM",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "",
                "descripcion": "",
                "fuente_datos": "Servicios cloud",
                "ejemplo_activo": "Backup, correo",
                "tipo_evento": "Accesos anómalos",
                "plataforma": "Consola cloud",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD(Patrimonio/Proceso/Documento)",
                "descripcion": "",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD-001 →",
                "descripcion": "Software de Diagnóstico Automotriz",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD-002 →",
                "descripcion": "Cabina de pintura",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD-003 →",
                "descripcion": "Base de datos de clientes",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD-004 →",
                "descripcion": "Planos y manuales técnicos",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            },
            {
                "elemento": "PD-005 →",
                "descripcion": "Computadores de oficina",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            }
        ]
        
        self.filename = "funcion_detectar.json"
        self.load_data()
        
        # Crear interfaz
        self.create_widgets()
        
        # Si es una aplicación independiente, iniciar el bucle principal
        if self.is_standalone:
            self.root.mainloop()
    
    def load_data(self):
        """Cargar datos desde archivo JSON si existe"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as file:
                    self.eventos_deteccion = json.load(file)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def save_data(self):
        """Guardar datos en archivo JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.eventos_deteccion, file, ensure_ascii=False, indent=2)
            
            messagebox.showinfo("Éxito", f"Datos guardados correctamente en {self.filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar datos: {str(e)}")
    
    def export_to_csv(self):
        """Exportar datos a CSV"""
        try:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                title="Exportar a CSV"
            )
            
            if not file_path:
                return  # Usuario canceló
            
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ["elemento", "descripcion", "fuente_datos", "ejemplo_activo", 
                             "tipo_evento", "plataforma", "severidad", "ejemplo", 
                             "accion_requerida", "responsable", "sla"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for evento in self.eventos_deteccion:
                    writer.writerow(evento)
            
            messagebox.showinfo("Éxito", f"Datos exportados correctamente a {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar datos: {str(e)}")
    
    def import_from_json(self):
        """Importar datos desde JSON"""
        try:
            file_path = filedialog.askopenfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                title="Importar desde JSON"
            )
            
            if not file_path:
                return  # Usuario canceló
            
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            
            # Validar estructura básica
            if not isinstance(data, list):
                messagebox.showerror("Error", "El archivo no contiene una lista de eventos")
                return
            
            # Validar campos requeridos
            required_fields = ["elemento", "descripcion", "fuente_datos", "ejemplo_activo", 
                              "tipo_evento", "plataforma", "severidad", "ejemplo", 
                              "accion_requerida", "responsable", "sla"]
            for item in data:
                if not all(field in item for field in required_fields):
                    messagebox.showerror("Error", "Algunos eventos no tienen todos los campos requeridos")
                    return
            
            # Actualizar datos
            self.eventos_deteccion = data
            self.refresh_table()
            
            messagebox.showinfo("Éxito", "Datos importados correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"Error al importar datos: {str(e)}")
    
    def create_widgets(self):
        # Frame principal con bordes redondeados y sombra (simulada)
        main_frame = tk.Frame(self.root, bg=self.bg_color, bd=0)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Inicializar status_label
        self.status_label = None
        
        # Título con estilo moderno
        title_frame = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        title_frame.pack(fill=tk.X, pady=10)
        
        # Línea decorativa superior
        separator_top = ttk.Separator(title_frame, orient="horizontal")
        separator_top.pack(fill=tk.X, pady=5)
        
        title_label = tk.Label(
            title_frame, 
            text="Función Detectar - Eventos de Seguridad", 
            font=self.title_font,
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(
            title_frame, 
            text="Matriz de Detección de Eventos y Respuesta", 
            font=self.subtitle_font,
            bg=self.bg_color,
            fg="#555555"
        )
        subtitle_label.pack(pady=(0, 10))
        
        # Línea decorativa inferior
        separator_bottom = ttk.Separator(title_frame, orient="horizontal")
        separator_bottom.pack(fill=tk.X, pady=5)
        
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
        
        # Botón Guardar Cambios
        save_button = tk.Button(
            button_frame, 
            text="💾 Guardar Cambios", 
            command=self.save_data,
            bg=self.accent_color,
            activebackground="#0000CC",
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
        
        # Botón Importar desde JSON
        import_button = tk.Button(
            button_frame, 
            text="📥 Importar JSON", 
            command=self.import_from_json,
            bg=self.secondary_color,
            activebackground="#4a2472",
            activeforeground="white",
            **button_style
        )
        import_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Botón Añadir Evento
        add_button = tk.Button(
            button_frame, 
            text="➕ Añadir Evento", 
            command=self.add_evento,
            bg=self.success_color,
            activebackground="#096409",
            activeforeground="white",
            **button_style
        )
        add_button.pack(side=tk.LEFT, padx=8, pady=5)
        
        # Panel de filtros
        filter_panel = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        filter_panel.pack(fill=tk.X, pady=(0, 15))
        
        # Contenedor para los filtros con efecto de tarjeta
        filter_card = tk.Frame(filter_panel, bg="white", bd=1, relief=tk.GROOVE, padx=15, pady=15)
        filter_card.pack(fill=tk.X)
        
        # Título del panel de filtros
        filter_title = tk.Label(
            filter_card,
            text="Filtros de Búsqueda",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=self.accent_color
        )
        filter_title.pack(anchor="w", pady=(0, 10))
        
        # Frame para los controles de filtro
        filter_controls = tk.Frame(filter_card, bg="white")
        filter_controls.pack(fill=tk.X)
        
        # Filtro por Fuente de Datos
        fuente_frame = tk.Frame(filter_controls, bg="white")
        fuente_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Label(
            fuente_frame,
            text="Fuente de Datos:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(anchor="w")
        
        self.fuente_filter = ttk.Combobox(
            fuente_frame,
            width=15,
            state="readonly"
        )
        self.fuente_filter['values'] = (
            "Todos", "Firewall/Router", "Servidores y PCs", "Clientes", 
            "Correo electrónico", "Cámaras", "Servicios cloud"
        )
        self.fuente_filter.current(0)
        self.fuente_filter.pack(pady=5)
        
        # Filtro por Tipo de Evento
        tipo_frame = tk.Frame(filter_controls, bg="white")
        tipo_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Label(
            tipo_frame,
            text="Tipo de Evento:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(anchor="w")
        
        self.tipo_filter = ttk.Combobox(
            tipo_frame,
            width=20,
            state="readonly"
        )
        self.tipo_filter['values'] = (
            "Todos", "Intentos de intrusión", "Malware, fallos de login", 
            "Transferencias sospechosas", "Phishing, malware adjunto", 
            "Desconexión, manipulación", "Accesos anómalos"
        )
        self.tipo_filter.current(0)
        self.tipo_filter.pack(pady=5)
        
        # Filtro por Severidad
        severidad_frame = tk.Frame(filter_controls, bg="white")
        severidad_frame.pack(side=tk.LEFT, padx=10)
        
        tk.Label(
            severidad_frame,
            text="Severidad:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(anchor="w")
        
        self.severidad_filter = ttk.Combobox(
            severidad_frame,
            width=15,
            state="readonly"
        )
        self.severidad_filter['values'] = (
            "Todos", "P0 – Crítica", "P1 – Alta", "P2 – Media", "P3 – Baja"
        )
        self.severidad_filter.current(0)
        self.severidad_filter.pack(pady=5)
        
        # Botones de filtro
        filter_buttons = tk.Frame(filter_controls, bg="white")
        filter_buttons.pack(side=tk.LEFT, padx=20)
        
        # Botón Aplicar Filtro
        apply_filter_button = tk.Button(
            filter_buttons, 
            text="🔍 Filtrar", 
            command=self.apply_filters,
            bg=self.accent_color,
            fg="white",
            font=("Segoe UI", 10),
            padx=15,
            pady=5,
            bd=0,
            cursor="hand2",
            activebackground="#0000CC",
            activeforeground="white"
        )
        apply_filter_button.pack(pady=(15, 5))
        
        # Botón Limpiar Filtros
        clear_filter_button = tk.Button(
            filter_buttons, 
            text="🔄 Limpiar", 
            command=self.clear_filters,
            bg="#e0e0e0",
            fg="#333333",
            font=("Segoe UI", 10),
            padx=15,
            pady=5,
            bd=0,
            cursor="hand2",
            activebackground="#cccccc",
            activeforeground="#333333"
        )
        clear_filter_button.pack()
        
        # Panel de tabla
        table_panel = tk.Frame(main_frame, bg=self.bg_color)
        table_panel.pack(fill=tk.BOTH, expand=True)
        
        # Contenedor para la tabla con efecto de tarjeta
        table_card = tk.Frame(table_panel, bg="white", bd=1, relief=tk.GROOVE)
        table_card.pack(fill=tk.BOTH, expand=True)
        
        # Título de la tabla
        table_header = tk.Frame(table_card, bg=self.accent_color, padx=15, pady=10)
        table_header.pack(fill=tk.X)
        
        table_title = tk.Label(
            table_header,
            text="📋 Matriz de Eventos de Detección",
            font=("Segoe UI", 12, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        table_title.pack(anchor="w")
        
        # Frame para la tabla
        table_frame = tk.Frame(table_card, bg="white", padx=15, pady=15)
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar con estilo moderno
        scrollbar_y = tk.Scrollbar(table_frame, width=16)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scrollbar_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL, width=16)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Estilo para la tabla
        style = ttk.Style()
        style.theme_use("clam")
        
        # Configurar estilo de encabezados
        style.configure(
            "Treeview.Heading",
            background=self.accent_color,
            foreground="white",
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
        
        # Crear tabla
        columns = ("elemento", "descripcion", "fuente_datos", "ejemplo_activo", 
                   "tipo_evento", "plataforma", "severidad", "ejemplo", 
                   "accion_requerida", "responsable", "sla")
        self.tree = ttk.Treeview(
            table_frame, 
            columns=columns, 
            show="headings", 
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )
        
        # Configurar columnas
        self.tree.heading("elemento", text="Elemento")
        self.tree.heading("descripcion", text="Descripción")
        self.tree.heading("fuente_datos", text="Fuente de datos")
        self.tree.heading("ejemplo_activo", text="Ejemplo / Activo asociado")
        self.tree.heading("tipo_evento", text="Tipo de evento detectado")
        self.tree.heading("plataforma", text="Plataforma")
        self.tree.heading("severidad", text="Severidad")
        self.tree.heading("ejemplo", text="Ejemplo")
        self.tree.heading("accion_requerida", text="Acción requerida")
        self.tree.heading("responsable", text="Responsable")
        self.tree.heading("sla", text="SLA")
        
        self.tree.column("elemento", width=100, anchor=tk.W)
        self.tree.column("descripcion", width=200, anchor=tk.W)
        self.tree.column("fuente_datos", width=120, anchor=tk.CENTER)
        self.tree.column("ejemplo_activo", width=120, anchor=tk.CENTER)
        self.tree.column("tipo_evento", width=150, anchor=tk.W)
        self.tree.column("plataforma", width=100, anchor=tk.CENTER)
        self.tree.column("severidad", width=100, anchor=tk.CENTER)
        self.tree.column("ejemplo", width=150, anchor=tk.W)
        self.tree.column("accion_requerida", width=150, anchor=tk.W)
        self.tree.column("responsable", width=100, anchor=tk.CENTER)
        self.tree.column("sla", width=120, anchor=tk.CENTER)
        
        # Configurar tags para colores alternados en filas
        self.tree.tag_configure("oddrow", background="#f9f9f9")
        self.tree.tag_configure("evenrow", background="white")
        self.tree.tag_configure("p0", background="#ffe6e6")
        self.tree.tag_configure("p1", background="#fff0e6")
        self.tree.tag_configure("p2", background="#ffffcc")
        self.tree.tag_configure("p3", background="#e6ffe6")
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar_y.config(command=self.tree.yview)
        scrollbar_x.config(command=self.tree.xview)
        
        # Vincular eventos
        self.tree.bind("<Double-1>", self.on_item_double_click)
        
        # Cargar datos en la tabla
        self.refresh_table()
        
        # Etiqueta de estado
        self.status_label = tk.Label(
            main_frame,
            text=f"Mostrando todos los eventos de detección ({len(self.eventos_deteccion)})",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg="#555555"
        )
        self.status_label.pack(pady=10, anchor="w")
    
    def refresh_table(self, fuente_filter="Todos", tipo_filter="Todos", severidad_filter="Todos"):
        """Actualizar la tabla con los datos actuales y filtros aplicados"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filtrar datos
        filtered_data = self.eventos_deteccion
        if fuente_filter != "Todos":
            filtered_data = [e for e in filtered_data if e["fuente_datos"] == fuente_filter]
        if tipo_filter != "Todos":
            filtered_data = [e for e in filtered_data if e["tipo_evento"] == tipo_filter]
        if severidad_filter != "Todos":
            filtered_data = [e for e in filtered_data if e["severidad"] == severidad_filter]
        
        # Insertar datos
        for i, evento in enumerate(filtered_data):
            # Determinar tag para colorear según severidad
            if evento["severidad"] == "P0 – Crítica":
                tag = ("p0",)
            elif evento["severidad"] == "P1 – Alta":
                tag = ("p1",)
            elif evento["severidad"] == "P2 – Media":
                tag = ("p2",)
            elif evento["severidad"] == "P3 – Baja":
                tag = ("p3",)
            else:
                tag = ("evenrow" if i % 2 == 0 else "oddrow",)
            
            self.tree.insert(
                "", 
                tk.END, 
                values=(
                    evento["elemento"], 
                    evento["descripcion"], 
                    evento["fuente_datos"], 
                    evento["ejemplo_activo"],
                    evento["tipo_evento"],
                    evento["plataforma"],
                    evento["severidad"],
                    evento["ejemplo"],
                    evento["accion_requerida"],
                    evento["responsable"],
                    evento["sla"]
                ),
                tags=tag
            )
        
        # Actualizar etiqueta de estado si existe
        if hasattr(self, 'status_label') and self.status_label is not None:
            if len(filtered_data) == len(self.eventos_deteccion):
                self.status_label.config(text=f"Mostrando todos los eventos de detección ({len(filtered_data)})")
            else:
                self.status_label.config(text=f"Mostrando {len(filtered_data)} de {len(self.eventos_deteccion)} eventos")
    
    def apply_filters(self):
        """Aplicar filtros seleccionados"""
        fuente = self.fuente_filter.get()
        tipo = self.tipo_filter.get()
        severidad = self.severidad_filter.get()
        
        self.refresh_table(fuente, tipo, severidad)
    
    def clear_filters(self):
        """Limpiar todos los filtros"""
        self.fuente_filter.current(0)
        self.tipo_filter.current(0)
        self.severidad_filter.current(0)
        
        self.refresh_table()
    
    def on_item_double_click(self, event):
        """Manejar doble clic en un elemento de la tabla"""
        item = self.tree.identify_row(event.y)
        if item:
            values = self.tree.item(item, "values")
            elemento = values[0]
            
            # Encontrar el evento correspondiente
            for i, evento in enumerate(self.eventos_deteccion):
                if evento["elemento"] == elemento:
                    self.edit_evento(i)
                    break
    
    def add_evento(self):
        """Abrir ventana para añadir un nuevo evento"""
        self.edit_evento(None)
    
    def edit_evento(self, index):
        """Abrir ventana para editar un evento o crear uno nuevo"""
        if index is not None:
            evento = self.eventos_deteccion[index]
            is_new = False
            dialog_title = f"Editar Evento: {evento['elemento']}"
        else:
            evento = {
                "elemento": "",
                "descripcion": "",
                "fuente_datos": "",
                "ejemplo_activo": "",
                "tipo_evento": "",
                "plataforma": "",
                "severidad": "",
                "ejemplo": "",
                "accion_requerida": "",
                "responsable": "",
                "sla": ""
            }
            is_new = True
            dialog_title = "Añadir Nuevo Evento"
        
        dialog = tk.Toplevel(self.root)
        dialog.title(dialog_title)
        dialog.geometry("800x600")
        dialog.configure(bg=self.bg_color)
        dialog.grab_set()  # Modal
        
        # Título del diálogo con estilo moderno
        title_frame = tk.Frame(dialog, bg=self.accent_color, padx=20, pady=15)
        title_frame.pack(fill=tk.X)
        
        dialog_title_label = tk.Label(
            title_frame,
            text=f"{'➕ Nuevo Evento' if is_new else '✏️ Editar Evento'}",
            font=("Segoe UI", 14, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        dialog_title_label.pack(anchor="w")
        
        # Frame principal con scroll
        main_frame = tk.Frame(dialog, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Canvas con scrollbar para el contenido
        canvas = tk.Canvas(main_frame, bg=self.bg_color, highlightthickness=0)
        scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Frame para el contenido con efecto de tarjeta
        content_card = tk.Frame(scrollable_frame, bg="white", bd=1, relief=tk.GROOVE, padx=20, pady=20)
        content_card.pack(fill=tk.X, expand=True)
        
        # Estilo común para etiquetas
        label_style = {
            "bg": "white",
            "anchor": "w",
            "font": ("Segoe UI", 10, "bold"),
            "fg": "#333333"
        }
        
        # Estilo común para entradas
        entry_style = {
            "font": ("Segoe UI", 10),
            "bg": "#f9f9f9",
            "relief": tk.FLAT,
            "bd": 1,
            "highlightthickness": 1,
            "highlightcolor": self.accent_color,
            "highlightbackground": "#e0e0e0"
        }
        
        # Campos del formulario
        row = 0
        
        # Elemento
        tk.Label(content_card, text="Elemento:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        elemento_entry = tk.Entry(content_card, width=30, **entry_style)
        elemento_entry.insert(0, evento["elemento"])
        elemento_entry.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Descripción
        tk.Label(content_card, text="Descripción:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        descripcion_text = tk.Text(content_card, width=50, height=3, **entry_style)
        descripcion_text.insert("1.0", evento["descripcion"])
        descripcion_text.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Fuente de datos
        tk.Label(content_card, text="Fuente de datos:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        fuente_combo = ttk.Combobox(content_card, width=25)
        fuente_combo['values'] = (
            "Firewall/Router", "Servidores y PCs", "Clientes", 
            "Correo electrónico", "Cámaras", "Servicios cloud"
        )
        if evento["fuente_datos"] in fuente_combo['values']:
            fuente_combo.set(evento["fuente_datos"])
        else:
            fuente_combo.insert(0, evento["fuente_datos"])
        fuente_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Ejemplo / Activo asociado
        tk.Label(content_card, text="Ejemplo / Activo:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        activo_entry = tk.Entry(content_card, width=30, **entry_style)
        activo_entry.insert(0, evento["ejemplo_activo"])
        activo_entry.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Tipo de evento detectado
        tk.Label(content_card, text="Tipo de evento:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        tipo_combo = ttk.Combobox(content_card, width=30)
        tipo_combo['values'] = (
            "Intentos de intrusión", "Malware, fallos de login", 
            "Transferencias sospechosas", "Phishing, malware adjunto", 
            "Desconexión, manipulación", "Accesos anómalos"
        )
        if evento["tipo_evento"] in tipo_combo['values']:
            tipo_combo.set(evento["tipo_evento"])
        else:
            tipo_combo.insert(0, evento["tipo_evento"])
        tipo_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Plataforma
        tk.Label(content_card, text="Plataforma:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        plataforma_combo = ttk.Combobox(content_card, width=25)
        plataforma_combo['values'] = ("SIEM", "SIEM/EDR", "Gateway correo", "Consola cloud")
        if evento["plataforma"] in plataforma_combo['values']:
            plataforma_combo.set(evento["plataforma"])
        else:
            plataforma_combo.insert(0, evento["plataforma"])
        plataforma_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Severidad
        tk.Label(content_card, text="Severidad:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        severidad_combo = ttk.Combobox(content_card, width=15)
        severidad_combo['values'] = ("P0 – Crítica", "P1 – Alta", "P2 – Media", "P3 – Baja")
        if evento["severidad"] in severidad_combo['values']:
            severidad_combo.set(evento["severidad"])
        else:
            severidad_combo.insert(0, evento["severidad"])
        severidad_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Ejemplo
        tk.Label(content_card, text="Ejemplo:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        ejemplo_entry = tk.Entry(content_card, width=50, **entry_style)
        ejemplo_entry.insert(0, evento["ejemplo"])
        ejemplo_entry.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Acción requerida
        tk.Label(content_card, text="Acción requerida:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        accion_combo = ttk.Combobox(content_card, width=25)
        accion_combo['values'] = ("Respuesta inmediata", "Mitigación urgente", "Revisión rutinaria", "Monitoreo continuo")
        if evento["accion_requerida"] in accion_combo['values']:
            accion_combo.set(evento["accion_requerida"])
        else:
            accion_combo.insert(0, evento["accion_requerida"])
        accion_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Responsable
        tk.Label(content_card, text="Responsable:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        responsable_combo = ttk.Combobox(content_card, width=15)
        responsable_combo['values'] = ("TI", "TI + SGSI", "SGSI", "IR Manager", "Comité SGSI")
        if evento["responsable"] in responsable_combo['values']:
            responsable_combo.set(evento["responsable"])
        else:
            responsable_combo.insert(0, evento["responsable"])
        responsable_combo.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # SLA
        tk.Label(content_card, text="SLA:", **label_style).grid(row=row, column=0, sticky="w", pady=(0, 5))
        sla_entry = tk.Entry(content_card, width=30, **entry_style)
        sla_entry.insert(0, evento["sla"])
        sla_entry.grid(row=row, column=1, sticky="w", pady=(0, 15), padx=10)
        row += 1
        
        # Panel de botones con estilo moderno
        button_panel = tk.Frame(dialog, bg=self.bg_color, padx=20, pady=15)
        button_panel.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Función para guardar cambios
        def save_evento():
            # Recopilar datos del formulario
            new_evento = {
                "elemento": elemento_entry.get(),
                "descripcion": descripcion_text.get("1.0", tk.END).strip(),
                "fuente_datos": fuente_combo.get(),
                "ejemplo_activo": activo_entry.get(),
                "tipo_evento": tipo_combo.get(),
                "plataforma": plataforma_combo.get(),
                "severidad": severidad_combo.get(),
                "ejemplo": ejemplo_entry.get(),
                "accion_requerida": accion_combo.get(),
                "responsable": responsable_combo.get(),
                "sla": sla_entry.get()
            }
            
            # Validar campos requeridos
            if not new_evento["elemento"] or not new_evento["fuente_datos"] or not new_evento["tipo_evento"]:
                messagebox.showerror("Error", "Los campos Elemento, Fuente de datos y Tipo de evento son obligatorios")
                return
            
            # Actualizar o añadir evento
            if index is not None:
                self.eventos_deteccion[index] = new_evento
            else:
                self.eventos_deteccion.append(new_evento)
            
            # Cerrar diálogo
            dialog.destroy()
            
            # Actualizar tabla
            self.refresh_table()
        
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
            command=save_evento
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
        
        # Si es un evento existente, añadir botón de eliminar
        if not is_new:
            delete_button = tk.Button(
                button_panel, 
                text="🗑️ Eliminar", 
                bg=self.danger_color,
                fg="white",
                font=("Segoe UI", 10),
                padx=20,
                pady=8,
                bd=0,
                cursor="hand2",
                activebackground="#c00000",
                activeforeground="white",
                command=lambda: self.delete_evento(dialog, index)
            )
            delete_button.pack(side=tk.LEFT, padx=10)
    
    def delete_evento(self, dialog, index):
        """Eliminar un evento"""
        if messagebox.askyesno("Confirmar", "¿Está seguro de que desea eliminar este evento?"):
            del self.eventos_deteccion[index]
            dialog.destroy()
            self.refresh_table()

# Si se ejecuta como programa principal
if __name__ == "__main__":
    app = FuncionDetectarApp()