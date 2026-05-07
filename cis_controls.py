import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from tkinter.font import Font

class CISControlsApp:
    def __init__(self, root=None):
        # Si se proporciona una ventana raíz, usar esa, si no crear una nueva
        if root:
            self.root = root
            self.is_standalone = False
        else:
            self.root = tk.Tk()
            self.root.title("Controles CIS para Seguridad Automotriz")
            self.root.geometry("1200x700")
            self.root.configure(bg="#f5f5f7")
            self.is_standalone = True
        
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
        
        # Datos de controles CIS
        self.cis_controls = [
            {
                "id": "PD-001",
                "asset": "Software de Diagnóstico Automotriz",
                "iso_controls": "A.5.14 Transferencia de la información, A.8.23 Filtrado web",
                "cis_control": "CIS Control 2 – Inventory and Control of Software Assets / CIS Control 4 – Secure Configuration",
                "justification": "Inventario y configuración segura de software crítico"
            },
            {
                "id": "PD-002",
                "asset": "Cabina de pintura",
                "iso_controls": "A.7.11 Utilidades de apoyo, A.7.9 Seguridad de los activos fuera de las instalaciones",
                "cis_control": "CIS Control 12 – Network Infrastructure Management",
                "justification": "Disponibilidad de servicios básicos para operaciones"
            },
            {
                "id": "PD-003",
                "asset": "Base de datos de clientes",
                "iso_controls": "A.8.12 Prevención de la fuga de datos, A.5.34 Privacidad de PII",
                "cis_control": "CIS Control 3 – Data Protection / CIS Control 6 – Access Control Management",
                "justification": "Protección de datos sensibles y control de accesos"
            },
            {
                "id": "PD-004",
                "asset": "Planos y manuales técnicos",
                "iso_controls": "A.7.5 protección contra amenazas físicas y ambientales, A.5.10 Uso aceptable de la información y otros activos asociados",
                "cis_control": "CIS Control 11 – Data Recovery / CIS Control 3 – Data Protection",
                "justification": "Resguardo documental y copias de seguridad"
            },
            {
                "id": "PD-005",
                "asset": "Computadores de oficina",
                "iso_controls": "A.8.23 Gestión de endpoints, A.7.9 Seguridad de los activos fuera de las instalaciones",
                "cis_control": "CIS Control 10 – Malware Defenses / CIS Control 7 – Continuous Vulnerability Management",
                "justification": "Defensa contra malware y vulnerabilidades en equipos de oficina"
            },
            {
                "id": "PD-006",
                "asset": "Correo electrónico institucional",
                "iso_controls": "A.5.23 Seguridad de la información para el uso de servicios en la nube, A.8.22 Segregación de redes",
                "cis_control": "CIS Control 9 – Email and Web Browser Protections / CIS Control 14 – Security Awareness Training",
                "justification": "Protección contra phishing y formación en ciberseguridad"
            },
            {
                "id": "PD-007",
                "asset": "Cámaras de seguridad",
                "iso_controls": "A.7.4 Supervisión de seguridad física, A.5.25 Evaluación y decisión sobre los eventos de SI",
                "cis_control": "CIS Control 13 – Network Monitoring and Defense",
                "justification": "Protección de la integridad de sistemas de videovigilancia"
            },
            {
                "id": "PD-008",
                "asset": "Herramientas de diagnóstico mecánico",
                "iso_controls": "A.7.9 Seguridad de los activos fuera de las instalaciones",
                "cis_control": "CIS Control 7 – Continuous Vulnerability Management / CIS Control 10 – Malware Defenses",
                "justification": "Garantizar calibración y seguridad en herramientas mecánicas"
            },
            {
                "id": "PD-009",
                "asset": "Archivos físicos de clientes",
                "iso_controls": "A.7.5 protección contra amenazas físicas y ambientales, A.5.10 Uso aceptable de la información y otros activos asociados",
                "cis_control": "CIS Control 11 – Data Recovery",
                "justification": "Custodia y respaldo digital de archivos sensibles"
            },
            {
                "id": "PD-010",
                "asset": "Inventario de pinturas e insumos",
                "iso_controls": "A.7.9 Seguridad de los activos fuera de las instalaciones, A.5.20 Abordar la seguridad de la información en los acuerdos con proveedores",
                "cis_control": "CIS Control 1 – Inventory and Control of Enterprise Assets",
                "justification": "Control de inventario de insumos y trazabilidad"
            },
            {
                "id": "PD-011",
                "asset": "Sistema contable",
                "iso_controls": "A.8.15 Actividades de seguimiento, A.5.19 Seguridad de la información en la relación con proveedores",
                "cis_control": "CIS Control 3 – Data Protection / CIS Control 11 – Data Recovery",
                "justification": "Integridad y disponibilidad de datos financieros"
            },
            {
                "id": "PD-012",
                "asset": "Fotografías de proyectos en curso",
                "iso_controls": "A.8.15 Actividades de seguimiento, A.5.10 Uso aceptable de la información y otros activos asociados",
                "cis_control": "CIS Control 3 – Data Protection",
                "justification": "Protección de información gráfica y respaldo"
            },
            {
                "id": "PD-013",
                "asset": "Extintores y alarmas",
                "iso_controls": "A.7.11 Utilidades de apoyo, A.7.9 Seguridad de los activos fuera de las instalaciones",
                "cis_control": "CIS Control 12 – Network Infrastructure Management",
                "justification": "Continuidad operativa y mitigación de impacto físico"
            },
            {
                "id": "PD-014",
                "asset": "Base de datos de proveedores",
                "iso_controls": "A.8.12 Prevención de la fuga de datos, A.5.19 Seguridad de la información en la relación con proveedores",
                "cis_control": "CIS Control 3 – Data Protection / CIS Control 15 – Service Provider Management",
                "justification": "Confidencialidad en relaciones con proveedores externos"
            },
            {
                "id": "PD-015",
                "asset": "Registro de vehículos en reparación",
                "iso_controls": "A.8.15 Actividades de seguimiento, A.5.10 Uso aceptable de la información y otros activos asociados",
                "cis_control": "CIS Control 1 – Inventory and Control of Enterprise Assets",
                "justification": "Trazabilidad de registros e inventarios digitales"
            }
        ]
        
        self.filename = "cis_controls.json"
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
                    self.cis_controls = json.load(file)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def save_data(self):
        """Guardar datos en archivo JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.cis_controls, file, ensure_ascii=False, indent=2)
            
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
                fieldnames = ["id", "asset", "iso_controls", "cis_control", "justification"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for control in self.cis_controls:
                    writer.writerow(control)
            
            messagebox.showinfo("Éxito", f"Datos exportados correctamente a {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar datos: {str(e)}")
    
    def create_widgets(self):
        # Frame principal con bordes redondeados y sombra (simulada)
        main_frame = tk.Frame(self.root, bg=self.bg_color, bd=0)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título con estilo moderno
        title_frame = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        title_frame.pack(fill=tk.X, pady=10)
        
        # Línea decorativa superior
        separator_top = ttk.Separator(title_frame, orient="horizontal")
        separator_top.pack(fill=tk.X, pady=5)
        
        title_label = tk.Label(
            title_frame, 
            text="Controles CIS para Seguridad Automotriz", 
            font=self.title_font,
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(
            title_frame, 
            text="Alineados a ISO 27001:2022 y CIS Controls v8.1", 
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
        
        # Botón Añadir Control
        add_button = tk.Button(
            button_frame, 
            text="✚ Añadir Control", 
            command=self.add_control,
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
        
        # Panel de filtrado con estilo moderno
        filter_panel = tk.Frame(main_frame, bg=self.bg_color, pady=10)
        filter_panel.pack(fill=tk.X, pady=10)
        
        # Contenedor para el filtro con efecto de tarjeta
        filter_card = tk.Frame(filter_panel, bg="white", bd=1, relief=tk.GROOVE, padx=15, pady=15)
        filter_card.pack(fill=tk.X)
        
        # Título del panel de filtros
        filter_title = tk.Label(
            filter_card,
            text="🔍 Filtrar Controles",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=self.accent_color
        )
        filter_title.pack(anchor="w", pady=(0, 10))
        
        # Frame para los controles de filtro
        filter_frame = tk.Frame(filter_card, bg="white")
        filter_frame.pack(fill=tk.X)
        
        # Filtro por ID
        id_filter_frame = tk.Frame(filter_frame, bg="white")
        id_filter_frame.pack(side=tk.LEFT, padx=(0, 15))
        
        tk.Label(
            id_filter_frame,
            text="ID:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        self.id_filter = tk.Entry(id_filter_frame, width=10, font=("Segoe UI", 10))
        self.id_filter.pack(side=tk.LEFT)
        
        # Filtro por Activo
        asset_filter_frame = tk.Frame(filter_frame, bg="white")
        asset_filter_frame.pack(side=tk.LEFT, padx=(0, 15))
        
        tk.Label(
            asset_filter_frame,
            text="Activo:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        self.asset_filter = tk.Entry(asset_filter_frame, width=15, font=("Segoe UI", 10))
        self.asset_filter.pack(side=tk.LEFT)
        
        # Filtro por Control CIS
        cis_filter_frame = tk.Frame(filter_frame, bg="white")
        cis_filter_frame.pack(side=tk.LEFT, padx=(0, 15))
        
        tk.Label(
            cis_filter_frame,
            text="Control CIS:",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        self.cis_filter = tk.Entry(cis_filter_frame, width=15, font=("Segoe UI", 10))
        self.cis_filter.pack(side=tk.LEFT)
        
        # Botón de filtrar
        filter_button = tk.Button(
            filter_frame, 
            text="🔍 Filtrar", 
            command=self.apply_filters,
            bg=self.accent_color,
            fg="white",
            font=("Segoe UI", 10),
            padx=15,
            pady=5,
            bd=0,
            cursor="hand2",
            activebackground="#005a9e",
            activeforeground="white"
        )
        filter_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Botón de limpiar filtros
        clear_button = tk.Button(
            filter_frame, 
            text="❌ Limpiar", 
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
        clear_button.pack(side=tk.LEFT)
        
        # Panel de tabla de controles con estilo moderno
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
            text="Controles CIS",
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
        
        # Crear tabla
        columns = ("id", "asset", "iso_controls", "cis_control", "justification")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", yscrollcommand=scrollbar.set)
        
        # Configurar columnas
        self.tree.heading("id", text="ID Activo")
        self.tree.heading("asset", text="Activo")
        self.tree.heading("iso_controls", text="Controles ISO 27001:2022")
        self.tree.heading("cis_control", text="CIS Control v8.1")
        self.tree.heading("justification", text="Justificación")
        
        self.tree.column("id", width=80, anchor=tk.CENTER)
        self.tree.column("asset", width=150, anchor=tk.W)
        self.tree.column("iso_controls", width=250, anchor=tk.W)
        self.tree.column("cis_control", width=300, anchor=tk.W)
        self.tree.column("justification", width=200, anchor=tk.W)
        
        # Configurar tags para colores alternados en filas
        self.tree.tag_configure("oddrow", background="#f9f9f9")
        self.tree.tag_configure("evenrow", background="white")
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Vincular eventos
        self.tree.bind("<Double-1>", self.on_item_double_click)
        
        # Cargar datos en la tabla
        self.refresh_table()
    
    def apply_filters(self):
        """Aplicar filtros a la tabla"""
        # Obtener valores de filtro
        id_filter = self.id_filter.get().strip().upper()
        asset_filter = self.asset_filter.get().strip().lower()
        cis_filter = self.cis_filter.get().strip().lower()
        
        # Actualizar tabla con filtros
        self.refresh_table(id_filter, asset_filter, cis_filter)
    
    def clear_filters(self):
        """Limpiar todos los filtros"""
        self.id_filter.delete(0, tk.END)
        self.asset_filter.delete(0, tk.END)
        self.cis_filter.delete(0, tk.END)
        self.refresh_table()
    
    def refresh_table(self, id_filter="", asset_filter="", cis_filter=""):
        """Actualizar la tabla con los datos actuales y aplicar filtros"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insertar datos filtrados
        row_count = 0
        for i, control in enumerate(self.cis_controls):
            # Aplicar filtros
            if id_filter and id_filter not in control["id"].upper():
                continue
            if asset_filter and asset_filter not in control["asset"].lower():
                continue
            if cis_filter and cis_filter not in control["cis_control"].lower():
                continue
            
            # Alternar colores de fila
            tag = "evenrow" if row_count % 2 == 0 else "oddrow"
            row_count += 1
            
            self.tree.insert(
                "", 
                tk.END, 
                values=(
                    control["id"], 
                    control["asset"], 
                    control["iso_controls"], 
                    control["cis_control"],
                    control["justification"]
                ),
                tags=(tag,)
            )
        
        # Mostrar mensaje si no hay resultados
        if row_count == 0 and (id_filter or asset_filter or cis_filter):
            messagebox.showinfo("Información", "No se encontraron controles que coincidan con los filtros aplicados.")
            self.clear_filters()
    
    def on_item_double_click(self, event):
        """Manejar doble clic en un elemento de la tabla"""
        item = self.tree.identify_row(event.y)
        if item:
            values = self.tree.item(item, "values")
            control_id = values[0]
            control = next((c for c in self.cis_controls if c["id"] == control_id), None)
            if control:
                self.edit_control(control)
    
    def add_control(self):
        """Abrir ventana para añadir un nuevo control"""
        self.open_control_dialog()
    
    def edit_control(self, control):
        """Abrir ventana para editar un control existente"""
        self.open_control_dialog(control)
    
    def open_control_dialog(self, control=None):
        """Abrir diálogo para añadir o editar un control"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Editar Control" if control else "Añadir Control")
        dialog.geometry("650x600")
        dialog.configure(bg=self.bg_color)
        dialog.grab_set()  # Modal
        
        # Título del diálogo con estilo moderno
        title_frame = tk.Frame(dialog, bg=self.accent_color, padx=20, pady=15)
        title_frame.pack(fill=tk.X)
        
        dialog_title = tk.Label(
            title_frame,
            text="✏️ " + ("Editar Control" if control else "Añadir Control"),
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
        
        # ID del activo
        tk.Label(frame, text="🔢 ID Activo:", **label_style).grid(row=0, column=0, sticky="w", pady=(0, 5))
        id_entry = tk.Entry(frame, width=20, font=("Segoe UI", 10))
        id_entry.grid(row=1, column=0, sticky="w", pady=(0, 15))
        
        # Activo
        tk.Label(frame, text="💻 Activo:", **label_style).grid(row=2, column=0, sticky="w", pady=(0, 5))
        asset_entry = tk.Entry(frame, width=50, font=("Segoe UI", 10))
        asset_entry.grid(row=3, column=0, columnspan=2, sticky="we", pady=(0, 15))
        
        # Controles ISO
        tk.Label(frame, text="📋 Controles ISO 27001:2022:", **label_style).grid(row=4, column=0, sticky="w", pady=(0, 5))
        iso_controls_text = tk.Text(frame, height=3, width=50, **text_style)
        iso_controls_text.grid(row=5, column=0, columnspan=2, sticky="we", pady=(0, 15))
        
        # CIS Control
        tk.Label(frame, text="🔒 CIS Control v8.1:", **label_style).grid(row=6, column=0, sticky="w", pady=(0, 5))
        cis_control_text = tk.Text(frame, height=3, width=50, **text_style)
        cis_control_text.grid(row=7, column=0, columnspan=2, sticky="we", pady=(0, 15))
        
        # Justificación
        tk.Label(frame, text="📝 Justificación:", **label_style).grid(row=8, column=0, sticky="w", pady=(0, 5))
        justification_text = tk.Text(frame, height=3, width=50, **text_style)
        justification_text.grid(row=9, column=0, columnspan=2, sticky="we", pady=(0, 15))
        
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
            command=lambda: self.save_control_dialog(
                dialog, 
                id_entry.get(),
                asset_entry.get(),
                iso_controls_text.get("1.0", tk.END).strip(),
                cis_control_text.get("1.0", tk.END).strip(),
                justification_text.get("1.0", tk.END).strip(),
                control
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
        if control:
            id_entry.insert(0, control["id"])
            id_entry.config(state="disabled")  # No permitir cambiar el ID
            asset_entry.insert(0, control["asset"])
            iso_controls_text.insert("1.0", control["iso_controls"])
            cis_control_text.insert("1.0", control["cis_control"])
            justification_text.insert("1.0", control["justification"])
    
    def save_control_dialog(self, dialog, id_val, asset, iso_controls, cis_control, justification, existing_control=None):
        """Guardar datos del diálogo de control"""
        # Validar campos obligatorios
        if not id_val or not asset or not iso_controls or not cis_control or not justification:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        # Crear o actualizar control
        if existing_control:
            # Actualizar control existente
            for control in self.cis_controls:
                if control["id"] == existing_control["id"]:
                    control["asset"] = asset
                    control["iso_controls"] = iso_controls
                    control["cis_control"] = cis_control
                    control["justification"] = justification
                    break
        else:
            # Verificar que el ID no exista
            if any(control["id"] == id_val for control in self.cis_controls):
                messagebox.showerror("Error", f"Ya existe un control con el ID {id_val}")
                return
            
            # Crear nuevo control
            new_control = {
                "id": id_val,
                "asset": asset,
                "iso_controls": iso_controls,
                "cis_control": cis_control,
                "justification": justification
            }
            self.cis_controls.append(new_control)
        
        # Actualizar tabla
        self.refresh_table()
        
        # Cerrar diálogo
        dialog.destroy()
        
        # Mostrar mensaje de éxito
        messagebox.showinfo("Éxito", "Control guardado correctamente")

# Si se ejecuta como programa principal
if __name__ == "__main__":
    app = CISControlsApp()