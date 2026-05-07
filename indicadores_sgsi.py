import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
from tkinter.font import Font
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import matplotlib
matplotlib.use("TkAgg")

class IndicadoresSGSIApp:
    def __init__(self, root=None):
        # Si se proporciona una ventana raíz, usar esa, si no crear una nueva
        if root:
            self.root = root
            self.is_standalone = False
        else:
            self.root = tk.Tk()
            self.root.title("Indicadores de Progreso y Eficacia SGSI (NIST CSF)")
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
        self.accent_color = "#0078d7"  # Azul Microsoft
        self.success_color = "#107C10"  # Verde Microsoft
        self.warning_color = "#d83b01"  # Naranja Microsoft
        self.danger_color = "#e81123"  # Rojo Microsoft
        self.secondary_color = "#5c2d91"  # Morado Microsoft
        
        # Umbrales para alertas (configurables)
        self.thresholds = {
            "verde": 90,  # OK: valor >= 90
            "amarillo": 70,  # Atención: 70 <= valor < 90
            "rojo": 0  # Riesgo: valor < 70
        }
        
        # Datos de indicadores predefinidos
        self.indicadores = [
            {
                "funcion": "Identify",
                "indicador": "% de activos inventariados",
                "valor": 95,
                "meta": 95,
                "frecuencia": "Mensual",
                "responsable": "Responsable SGSI"
            },
            {
                "funcion": "Identify",
                "indicador": "% de activos con dueño asignado",
                "valor": 100,
                "meta": 100,
                "frecuencia": "Mensual",
                "responsable": "Comité SGSI"
            },
            {
                "funcion": "Identify",
                "indicador": "Tiempo promedio en actualizar inventario",
                "valor": 85,  # Convertido a porcentaje (7 días = 100%, 14 días = 0%)
                "meta": 100,  # Meta: <= 7 días
                "frecuencia": "Mensual",
                "responsable": "Responsable SGSI"
            },
            {
                "funcion": "Protect",
                "indicador": "% endpoints con antivirus/EDR actualizado",
                "valor": 96,
                "meta": 95,
                "frecuencia": "Mensual",
                "responsable": "IT Lead"
            },
            {
                "funcion": "Protect",
                "indicador": "% de parches aplicados dentro de 30 días",
                "valor": 88,
                "meta": 90,
                "frecuencia": "Mensual",
                "responsable": "IT Lead"
            },
            {
                "funcion": "Protect",
                "indicador": "% de cuentas con MFA activado",
                "valor": 97,
                "meta": 95,
                "frecuencia": "Mensual",
                "responsable": "IT Lead"
            },
            {
                "funcion": "Protect",
                "indicador": "% de usuarios capacitados en seguridad",
                "valor": 100,
                "meta": 100,
                "frecuencia": "Anual",
                "responsable": "RRHH / SGSI"
            },
            {
                "funcion": "Detect",
                "indicador": "MTTD (Mean Time To Detect)",
                "valor": 75,  # Convertido a porcentaje (1h = 100%, 4h = 0%)
                "meta": 100,  # Meta: < 1 hora
                "frecuencia": "Mensual",
                "responsable": "IT Lead / MSSP"
            },
            {
                "funcion": "Detect",
                "indicador": "% incidentes detectados internamente vs externamente",
                "valor": 82,
                "meta": 80,
                "frecuencia": "Trimestral",
                "responsable": "Responsable SGSI"
            },
            {
                "funcion": "Detect",
                "indicador": "Ratio de falsos positivos vs incidentes válidos",
                "valor": 85,  # Convertido a porcentaje (20% = 100%, 40% = 0%)
                "meta": 100,  # Meta: < 20%
                "frecuencia": "Mensual",
                "responsable": "Responsable SGSI"
            },
            {
                "funcion": "Respond",
                "indicador": "MTTR (Mean Time To Respond)",
                "valor": 80,  # Convertido a porcentaje (4h = 100%, 8h = 0%)
                "meta": 100,  # Meta: < 4 horas
                "frecuencia": "Mensual",
                "responsable": "IR Manager"
            },
            {
                "funcion": "Respond",
                "indicador": "% incidentes con plan documentado y cerrado",
                "valor": 100,
                "meta": 100,
                "frecuencia": "Trimestral",
                "responsable": "SGSI"
            },
            {
                "funcion": "Respond",
                "indicador": "% de simulacros/tabletops realizados",
                "valor": 100,
                "meta": 100,
                "frecuencia": "Anual",
                "responsable": "Comité SGSI"
            },
            {
                "funcion": "Recover",
                "indicador": "% de backups exitosos en último ciclo",
                "valor": 99,
                "meta": 99,
                "frecuencia": "Mensual",
                "responsable": "IT Lead"
            },
            {
                "funcion": "Recover",
                "indicador": "% de pruebas de restauración exitosas",
                "valor": 92,
                "meta": 95,
                "frecuencia": "Trimestral",
                "responsable": "IT Lead"
            },
            {
                "funcion": "Recover",
                "indicador": "RTO alcanzado en pruebas reales",
                "valor": 95,
                "meta": 90,
                "frecuencia": "Trimestral",
                "responsable": "Comité SGSI"
            },
            {
                "funcion": "Recover",
                "indicador": "Mejoras implementadas tras lecciones aprendidas",
                "valor": 100,
                "meta": 100,
                "frecuencia": "Post-incidente",
                "responsable": "Comité SGSI"
            }
        ]
        
        self.filename = "indicadores_sgsi.json"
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
                    self.indicadores = json.load(file)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def save_data(self):
        """Guardar datos en archivo JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.indicadores, file, ensure_ascii=False, indent=2)
            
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
                fieldnames = ["funcion", "indicador", "valor", "meta", "frecuencia", "responsable"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for indicador in self.indicadores:
                    writer.writerow(indicador)
            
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
                messagebox.showerror("Error", "El archivo no contiene una lista de indicadores")
                return
            
            # Validar campos requeridos
            required_fields = ["funcion", "indicador", "valor", "meta", "frecuencia", "responsable"]
            for item in data:
                if not all(field in item for field in required_fields):
                    messagebox.showerror("Error", "Algunos indicadores no tienen todos los campos requeridos")
                    return
            
            # Actualizar datos
            self.indicadores = data
            self.refresh_table()
            self.update_chart()
            self.update_alerts()
            
            messagebox.showinfo("Éxito", "Datos importados correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"Error al importar datos: {str(e)}")
    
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
            text="Indicadores de Progreso y Eficacia SGSI", 
            font=self.title_font,
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(10, 5))
        
        subtitle_label = tk.Label(
            title_frame, 
            text="Basado en el Marco NIST Cybersecurity Framework (CSF)", 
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
        
        # Panel de contenido principal (gráfico y tabla)
        content_panel = tk.Frame(main_frame, bg=self.bg_color)
        content_panel.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Panel izquierdo (gráfico)
        left_panel = tk.Frame(content_panel, bg=self.bg_color)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Contenedor para el gráfico con efecto de tarjeta
        chart_card = tk.Frame(left_panel, bg="white", bd=1, relief=tk.GROOVE)
        chart_card.pack(fill=tk.BOTH, expand=True)
        
        # Título del gráfico
        chart_header = tk.Frame(chart_card, bg=self.accent_color, padx=15, pady=10)
        chart_header.pack(fill=tk.X)
        
        chart_title = tk.Label(
            chart_header,
            text="📊 Gráfico de Indicadores por Función",
            font=("Segoe UI", 12, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        chart_title.pack(anchor="w")
        
        # Frame para el gráfico
        self.chart_frame = tk.Frame(chart_card, bg="white", padx=15, pady=15)
        self.chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear gráfico
        self.create_chart()
        
        # Panel derecho (tabla y alertas)
        right_panel = tk.Frame(content_panel, bg=self.bg_color, width=500)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Panel superior derecho (tabla)
        table_panel = tk.Frame(right_panel, bg=self.bg_color)
        table_panel.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Contenedor para la tabla con efecto de tarjeta
        table_card = tk.Frame(table_panel, bg="white", bd=1, relief=tk.GROOVE)
        table_card.pack(fill=tk.BOTH, expand=True)
        
        # Título de la tabla
        table_header = tk.Frame(table_card, bg=self.accent_color, padx=15, pady=10)
        table_header.pack(fill=tk.X)
        
        table_title = tk.Label(
            table_header,
            text="📋 Tabla de Indicadores",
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
        columns = ("funcion", "indicador", "valor", "meta", "frecuencia", "responsable")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", yscrollcommand=scrollbar.set)
        
        # Configurar columnas
        self.tree.heading("funcion", text="Función")
        self.tree.heading("indicador", text="Indicador")
        self.tree.heading("valor", text="Valor (%)")
        self.tree.heading("meta", text="Meta (%)")
        self.tree.heading("frecuencia", text="Frecuencia")
        self.tree.heading("responsable", text="Responsable")
        
        self.tree.column("funcion", width=80, anchor=tk.CENTER)
        self.tree.column("indicador", width=200, anchor=tk.W)
        self.tree.column("valor", width=80, anchor=tk.CENTER)
        self.tree.column("meta", width=80, anchor=tk.CENTER)
        self.tree.column("frecuencia", width=100, anchor=tk.CENTER)
        self.tree.column("responsable", width=120, anchor=tk.W)
        
        # Configurar tags para colores alternados en filas
        self.tree.tag_configure("oddrow", background="#f9f9f9")
        self.tree.tag_configure("evenrow", background="white")
        self.tree.tag_configure("verde", background="#e6ffe6")
        self.tree.tag_configure("amarillo", background="#ffffcc")
        self.tree.tag_configure("rojo", background="#ffe6e6")
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)
        
        # Vincular eventos
        self.tree.bind("<Double-1>", self.on_item_double_click)
        
        # Panel inferior derecho (alertas y configuración)
        bottom_panel = tk.Frame(right_panel, bg=self.bg_color)
        bottom_panel.pack(fill=tk.BOTH, expand=False, pady=(10, 0))
        
        # Panel de alertas
        alerts_panel = tk.Frame(bottom_panel, bg=self.bg_color)
        alerts_panel.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Contenedor para las alertas con efecto de tarjeta
        alerts_card = tk.Frame(alerts_panel, bg="white", bd=1, relief=tk.GROOVE)
        alerts_card.pack(fill=tk.BOTH, expand=True)
        
        # Título de las alertas
        alerts_header = tk.Frame(alerts_card, bg=self.warning_color, padx=15, pady=10)
        alerts_header.pack(fill=tk.X)
        
        self.alerts_title = tk.Label(
            alerts_header,
            text="⚠️ Alertas: 0 indicadores en riesgo",
            font=("Segoe UI", 12, "bold"),
            bg=self.warning_color,
            fg="white"
        )
        self.alerts_title.pack(anchor="w")
        
        # Frame para las alertas
        alerts_frame = tk.Frame(alerts_card, bg="white", padx=15, pady=15)
        alerts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Lista de alertas
        self.alerts_list = tk.Text(alerts_frame, height=5, bg="white", fg="#333333", font=("Segoe UI", 10))
        self.alerts_list.pack(fill=tk.BOTH, expand=True)
        self.alerts_list.config(state=tk.DISABLED)
        
        # Panel de configuración
        config_panel = tk.Frame(bottom_panel, bg=self.bg_color)
        config_panel.pack(fill=tk.BOTH, expand=True)
        
        # Contenedor para la configuración con efecto de tarjeta
        config_card = tk.Frame(config_panel, bg="white", bd=1, relief=tk.GROOVE, padx=15, pady=15)
        config_card.pack(fill=tk.BOTH, expand=True)
        
        # Título de la configuración
        config_title = tk.Label(
            config_card,
            text="⚙️ Configuración de Umbrales",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg=self.accent_color
        )
        config_title.pack(anchor="w", pady=(0, 10))
        
        # Frame para los controles de configuración
        config_controls = tk.Frame(config_card, bg="white")
        config_controls.pack(fill=tk.X)
        
        # Umbral Verde
        verde_frame = tk.Frame(config_controls, bg="white")
        verde_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            verde_frame,
            text="🟢 Verde (OK):",
            font=("Segoe UI", 10),
            bg="white",
            fg="#107C10"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        tk.Label(
            verde_frame,
            text="Valor ≥",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT)
        
        self.verde_threshold = tk.Scale(
            verde_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=200,
            bg="white",
            highlightthickness=0,
            command=self.update_thresholds
        )
        self.verde_threshold.set(self.thresholds["verde"])
        self.verde_threshold.pack(side=tk.LEFT)
        
        # Umbral Amarillo
        amarillo_frame = tk.Frame(config_controls, bg="white")
        amarillo_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            amarillo_frame,
            text="🟡 Amarillo (Atención):",
            font=("Segoe UI", 10),
            bg="white",
            fg="#d83b01"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        tk.Label(
            amarillo_frame,
            text="Valor ≥",
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT)
        
        self.amarillo_threshold = tk.Scale(
            amarillo_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=200,
            bg="white",
            highlightthickness=0,
            command=self.update_thresholds
        )
        self.amarillo_threshold.set(self.thresholds["amarillo"])
        self.amarillo_threshold.pack(side=tk.LEFT)
        
        # Umbral Rojo (informativo)
        rojo_frame = tk.Frame(config_controls, bg="white")
        rojo_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            rojo_frame,
            text="🔴 Rojo (Riesgo):",
            font=("Segoe UI", 10),
            bg="white",
            fg="#e81123"
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        tk.Label(
            rojo_frame,
            text="Valor < " + str(self.thresholds["amarillo"]),
            font=("Segoe UI", 10),
            bg="white",
            fg="#333333"
        ).pack(side=tk.LEFT)
        self.rojo_label = rojo_frame.winfo_children()[-1]
        
        # Cargar datos en la tabla
        self.refresh_table()
        
        # Actualizar alertas
        self.update_alerts()
    
    def create_chart(self):
        """Crear gráfico de radar"""
        # Limpiar frame
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        # Crear figura y ejes
        self.fig, self.ax = plt.subplots(figsize=(6, 5), subplot_kw=dict(polar=True))
        
        # Calcular valores promedio por función
        funciones = ["Identify", "Protect", "Detect", "Respond", "Recover"]
        valores = []
        
        for funcion in funciones:
            indicadores_funcion = [ind for ind in self.indicadores if ind["funcion"] == funcion]
            if indicadores_funcion:
                promedio = sum(ind["valor"] for ind in indicadores_funcion) / len(indicadores_funcion)
                valores.append(promedio)
            else:
                valores.append(0)
        
        # Cerrar el polígono repitiendo el primer valor
        valores.append(valores[0])
        funciones.append(funciones[0])
        
        # Convertir a radianes
        angulos = np.linspace(0, 2*np.pi, len(funciones), endpoint=True)
        
        # Dibujar gráfico de radar
        self.ax.plot(angulos, valores, 'o-', linewidth=2, color=self.accent_color)
        self.ax.fill(angulos, valores, alpha=0.25, color=self.accent_color)
        
        # Configurar etiquetas y límites
        self.ax.set_thetagrids(np.degrees(angulos[:-1]), funciones[:-1])
        self.ax.set_ylim(0, 100)
        self.ax.set_yticks([20, 40, 60, 80, 100])
        self.ax.set_yticklabels(["20%", "40%", "60%", "80%", "100%"])
        self.ax.grid(True)
        
        # Añadir título
        self.ax.set_title("Efectividad por Función NIST CSF", fontsize=12, pad=15)
        
        # Crear canvas para mostrar el gráfico en Tkinter
        canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def update_chart(self):
        """Actualizar gráfico con nuevos valores"""
        # Calcular valores promedio por función
        funciones = ["Identify", "Protect", "Detect", "Respond", "Recover"]
        valores = []
        
        for funcion in funciones:
            indicadores_funcion = [ind for ind in self.indicadores if ind["funcion"] == funcion]
            if indicadores_funcion:
                promedio = sum(ind["valor"] for ind in indicadores_funcion) / len(indicadores_funcion)
                valores.append(promedio)
            else:
                valores.append(0)
        
        # Cerrar el polígono repitiendo el primer valor
        valores.append(valores[0])
        
        # Convertir a radianes
        angulos = np.linspace(0, 2*np.pi, len(valores), endpoint=True)
        
        # Actualizar gráfico
        self.ax.clear()
        self.ax.plot(angulos, valores, 'o-', linewidth=2, color=self.accent_color)
        self.ax.fill(angulos, valores, alpha=0.25, color=self.accent_color)
        
        # Configurar etiquetas y límites
        funciones.append(funciones[0])  # Añadir el primer elemento al final para cerrar el círculo
        self.ax.set_thetagrids(np.degrees(angulos[:-1]), funciones[:-1])
        self.ax.set_ylim(0, 100)
        self.ax.set_yticks([20, 40, 60, 80, 100])
        self.ax.set_yticklabels(["20%", "40%", "60%", "80%", "100%"])
        self.ax.grid(True)
        
        # Añadir título
        self.ax.set_title("Efectividad por Función NIST CSF", fontsize=12, pad=15)
        
        # Redibujar canvas
        self.fig.canvas.draw()
    
    def refresh_table(self):
        """Actualizar la tabla con los datos actuales"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insertar datos
        for i, indicador in enumerate(self.indicadores):
            # Determinar color según umbral
            if indicador["valor"] >= self.thresholds["verde"]:
                tag = "verde"
            elif indicador["valor"] >= self.thresholds["amarillo"]:
                tag = "amarillo"
            else:
                tag = "rojo"
            
            self.tree.insert(
                "", 
                tk.END, 
                values=(
                    indicador["funcion"], 
                    indicador["indicador"], 
                    indicador["valor"], 
                    indicador["meta"],
                    indicador["frecuencia"],
                    indicador["responsable"]
                ),
                tags=(tag,)
            )
    
    def update_alerts(self):
        """Actualizar panel de alertas"""
        # Contar alertas por severidad
        alertas_amarillas = []
        alertas_rojas = []
        
        for indicador in self.indicadores:
            if indicador["valor"] < self.thresholds["amarillo"]:
                alertas_rojas.append(f"🔴 {indicador['funcion']} - {indicador['indicador']} ({indicador['valor']}%)")
            elif indicador["valor"] < self.thresholds["verde"]:
                alertas_amarillas.append(f"🟡 {indicador['funcion']} - {indicador['indicador']} ({indicador['valor']}%)")
        
        # Actualizar título de alertas
        total_alertas = len(alertas_amarillas) + len(alertas_rojas)
        self.alerts_title.config(text=f"⚠️ Alertas: {total_alertas} indicadores en riesgo")
        
        # Actualizar lista de alertas
        self.alerts_list.config(state=tk.NORMAL)
        self.alerts_list.delete(1.0, tk.END)
        
        if total_alertas == 0:
            self.alerts_list.insert(tk.END, "✅ No hay indicadores en riesgo actualmente.")
        else:
            for alerta in alertas_rojas:
                self.alerts_list.insert(tk.END, alerta + "\n")
            for alerta in alertas_amarillas:
                self.alerts_list.insert(tk.END, alerta + "\n")
        
        self.alerts_list.config(state=tk.DISABLED)
    
    def update_thresholds(self, *args):
        """Actualizar umbrales y refrescar visualizaciones"""
        # Obtener nuevos valores
        verde = self.verde_threshold.get()
        amarillo = self.amarillo_threshold.get()
        
        # Validar que verde sea mayor que amarillo
        if verde < amarillo:
            self.amarillo_threshold.set(verde)
            amarillo = verde
        
        # Actualizar umbrales
        self.thresholds["verde"] = verde
        self.thresholds["amarillo"] = amarillo
        
        # Actualizar etiqueta de rojo
        self.rojo_label.config(text=f"Valor < {amarillo}")
        
        # Refrescar visualizaciones
        self.refresh_table()
        self.update_alerts()
    
    def on_item_double_click(self, event):
        """Manejar doble clic en un elemento de la tabla"""
        item = self.tree.identify_row(event.y)
        if item:
            values = self.tree.item(item, "values")
            funcion = values[0]
            indicador_texto = values[1]
            
            # Encontrar el indicador correspondiente
            for i, indicador in enumerate(self.indicadores):
                if indicador["funcion"] == funcion and indicador["indicador"] == indicador_texto:
                    self.edit_indicador(i)
                    break
    
    def edit_indicador(self, index):
        """Abrir ventana para editar un indicador"""
        indicador = self.indicadores[index]
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Editar Indicador: {indicador['indicador']}")
        dialog.geometry("500x400")
        dialog.configure(bg=self.bg_color)
        dialog.grab_set()  # Modal
        
        # Título del diálogo con estilo moderno
        title_frame = tk.Frame(dialog, bg=self.accent_color, padx=20, pady=15)
        title_frame.pack(fill=tk.X)
        
        dialog_title = tk.Label(
            title_frame,
            text=f"✏️ Editar Indicador",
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
        
        # Función (no editable)
        tk.Label(frame, text="Función:", **label_style).grid(row=0, column=0, sticky="w", pady=(0, 5))
        funcion_label = tk.Label(frame, text=indicador["funcion"], bg="white", font=("Segoe UI", 10))
        funcion_label.grid(row=0, column=1, sticky="w", pady=(0, 15))
        
        # Indicador (no editable)
        tk.Label(frame, text="Indicador:", **label_style).grid(row=1, column=0, sticky="w", pady=(0, 5))
        indicador_label = tk.Label(frame, text=indicador["indicador"], bg="white", font=("Segoe UI", 10), wraplength=300)
        indicador_label.grid(row=1, column=1, sticky="w", pady=(0, 15))
        
        # Valor (editable con slider)
        tk.Label(frame, text="Valor (%):", **label_style).grid(row=2, column=0, sticky="w", pady=(0, 5))
        valor_frame = tk.Frame(frame, bg="white")
        valor_frame.grid(row=2, column=1, sticky="w", pady=(0, 15))
        
        valor_slider = tk.Scale(
            valor_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=200,
            bg="white",
            highlightthickness=0
        )
        valor_slider.set(indicador["valor"])
        valor_slider.pack(side=tk.LEFT)
        
        valor_label = tk.Label(valor_frame, text=f"{indicador['valor']}%", bg="white", font=("Segoe UI", 10))
        valor_label.pack(side=tk.LEFT, padx=10)
        
        # Actualizar etiqueta al mover el slider
        def update_valor_label(val):
            valor_label.config(text=f"{int(float(val))}%")
        
        valor_slider.config(command=update_valor_label)
        
        # Meta (no editable)
        tk.Label(frame, text="Meta (%):", **label_style).grid(row=3, column=0, sticky="w", pady=(0, 5))
        meta_label = tk.Label(frame, text=f"{indicador['meta']}%", bg="white", font=("Segoe UI", 10))
        meta_label.grid(row=3, column=1, sticky="w", pady=(0, 15))
        
        # Frecuencia (no editable)
        tk.Label(frame, text="Frecuencia:", **label_style).grid(row=4, column=0, sticky="w", pady=(0, 5))
        frecuencia_label = tk.Label(frame, text=indicador["frecuencia"], bg="white", font=("Segoe UI", 10))
        frecuencia_label.grid(row=4, column=1, sticky="w", pady=(0, 15))
        
        # Responsable (no editable)
        tk.Label(frame, text="Responsable:", **label_style).grid(row=5, column=0, sticky="w", pady=(0, 5))
        responsable_label = tk.Label(frame, text=indicador["responsable"], bg="white", font=("Segoe UI", 10))
        responsable_label.grid(row=5, column=1, sticky="w", pady=(0, 15))
        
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
            command=lambda: self.save_indicador_dialog(dialog, index, int(valor_slider.get()))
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
    
    def save_indicador_dialog(self, dialog, index, valor):
        """Guardar cambios en el indicador"""
        # Actualizar valor
        self.indicadores[index]["valor"] = valor
        
        # Cerrar diálogo
        dialog.destroy()
        
        # Actualizar visualizaciones
        self.refresh_table()
        self.update_chart()
        self.update_alerts()

# Si se ejecuta como programa principal
if __name__ == "__main__":
    app = IndicadoresSGSIApp()