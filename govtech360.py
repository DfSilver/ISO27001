from flask import Flask, render_template, request, redirect, url_for, send_file, jsonify
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os
from io import BytesIO
import random
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'clave-secreta-govtech360'

# Datos iniciales para la aplicación
activos = [
    {"id": 1, "nombre": "Equipos de soporte técnico", "descripcion": "Computadoras usadas para atender incidentes y tickets", "valor": "Alto"},
    {"id": 2, "nombre": "Información clasificada", "descripcion": "Documentos sensibles de la organización", "valor": "Crítico"},
    {"id": 3, "nombre": "Personal de soporte", "descripcion": "Usuarios que gestionan los equipos", "valor": "Medio"},
    {"id": 4, "nombre": "Red interna", "descripcion": "Conectividad que soporta los equipos", "valor": "Alto"}
]

amenazas = [
    {"id": 1, "nombre": "Acceso no autorizado", "descripcion": "Personas ajenas ingresan a la información clasificada"},
    {"id": 2, "nombre": "Pérdida de confidencialidad", "descripcion": "La información se copia, roba o divulga"},
    {"id": 3, "nombre": "Alteración de datos", "descripcion": "Manipulación de datos sensibles"},
    {"id": 4, "nombre": "Indisponibilidad", "descripcion": "Bloqueo o daño de equipos por mal uso"}
]

vulnerabilidades = [
    {"id": 1, "nombre": "Equipos desatendidos", "descripcion": "Estaciones de trabajo sin supervisión"},
    {"id": 2, "nombre": "Falta de control de acceso físico", "descripcion": "Puertas abiertas sin controles, sin bloqueo de pantalla"},
    {"id": 3, "nombre": "Políticas débiles de seguridad", "descripcion": "No existe obligación de bloqueos automáticos"},
    {"id": 4, "nombre": "Concientización insuficiente", "descripcion": "El personal no sigue protocolos de seguridad"}
]

riesgos = [
    {"id": 1, "activo": "Información clasificada", "amenaza": "Acceso no autorizado", "probabilidad": "Alta", "impacto": "Crítico", "nivel": "Muy Alto", "estado": "Pendiente", "controles": "Control preventivo y detectivo"},
    {"id": 2, "activo": "Equipos de soporte", "amenaza": "Pérdida de confidencialidad", "probabilidad": "Alta", "impacto": "Alto", "nivel": "Alto", "estado": "En proceso", "controles": "Control preventivo"},
    {"id": 3, "activo": "Red interna", "amenaza": "Alteración de datos", "probabilidad": "Media", "impacto": "Alto", "nivel": "Alto", "estado": "En proceso", "controles": "Control detectivo"},
    {"id": 4, "activo": "Personal de soporte", "amenaza": "Indisponibilidad", "probabilidad": "Media", "impacto": "Medio", "nivel": "Medio", "estado": "Mitigado", "controles": "Control correctivo"}
]

controles = [
    {"id": 1, "categoria": "Técnico", "nombre": "Configurar bloqueo automático de pantalla (5 min), cifrado de disco, autenticación multifactor", "estado": "No cumple", "observacion": "", "responsable": ""},
    {"id": 2, "categoria": "Físico", "nombre": "Políticas de acceso restringido a áreas de equipos, uso de credenciales", "estado": "En progreso", "observacion": "", "responsable": ""},
    {"id": 3, "categoria": "Organizativos", "nombre": "Campañas de concientización, manual de políticas de uso", "estado": "Cumple", "observacion": "", "responsable": ""},
    {"id": 4, "categoria": "Procedimentales", "nombre": "Auditorías periódicas, supervisión de accesos", "estado": "En progreso", "observacion": "", "responsable": ""}
]

plan_tratamiento = [
    {"id": 1, "riesgo": "Acceso no autorizado a información clasificada", "medida": "Bloqueo automático, MFA, control de accesos", "responsable": "Responsable TI", "prioridad": "Alta"},
    {"id": 2, "riesgo": "Pérdida de confidencialidad", "medida": "Cifrado de discos, copias seguras", "responsable": "Responsable Seguridad", "prioridad": "Alta"},
    {"id": 3, "riesgo": "Alteración de datos", "medida": "Logs de auditoría y control de cambios", "responsable": "Jefe de TI", "prioridad": "Media"},
    {"id": 4, "riesgo": "Indisponibilidad de equipos", "medida": "Procedimientos de contingencia", "responsable": "Soporte Técnico", "prioridad": "Media"}
]

principios_cobit = [
    {"id": 1, "nombre": "Satisfacer las necesidades de los interesados", "descripcion": "Garantizar la disponibilidad de los servicios críticos (software contable, BD de clientes y cámaras), asegurando atención continua al cliente.", "nivel": 75, "responsable": "Director de TI", "acciones": "Mejorar la comunicación con stakeholders"},
    {"id": 2, "nombre": "Cobertura integral de la organización", "descripcion": "Involucrar a todas las áreas (producción, administración, soporte y dirección) en los procesos de TI.", "nivel": 60, "responsable": "Director de TI", "acciones": "Ampliar la participación de todas las áreas"},
    {"id": 3, "nombre": "Aplicar un marco integrado", "descripcion": "Unificar MAGERIT, ISO 27001 y ANS bajo la estructura de COBIT 5.", "nivel": 85, "responsable": "Director de TI", "acciones": "Completar la integración de marcos"},
    {"id": 4, "nombre": "Enfoque holístico", "descripcion": "Usar los siete habilitadores de COBIT (principios, procesos, estructuras, cultura, información, personas y servicios).", "nivel": 50, "responsable": "Director de TI", "acciones": "Implementar habilitadores faltantes"},
    {"id": 5, "nombre": "Separar gobierno y gestión", "descripcion": "Dirección define políticas y metas; administración (soporte y TI) ejecuta y controla.", "nivel": 70, "responsable": "Director de TI", "acciones": "Definir claramente roles y responsabilidades"}
]

habilitadores_cobit = [
    {"id": 1, "nombre": "Principios, políticas y marcos", "descripcion": "Política de seguridad basada en ISO 27001 y ANS."},
    {"id": 2, "nombre": "Procesos", "descripcion": "Flujo de incidentes y mantenimiento definido por MAGERIT."},
    {"id": 3, "nombre": "Estructuras organizativas", "descripcion": "Roles definidos: administrador TI, encargado de soporte, dirección general."},
    {"id": 4, "nombre": "Cultura, ética y comportamiento", "descripcion": "Capacitación constante en ciberseguridad."},
    {"id": 5, "nombre": "Información", "descripcion": "Integridad y confidencialidad de la base de datos de clientes y contabilidad."},
    {"id": 6, "nombre": "Personas, habilidades y competencias", "descripcion": "Formación técnica del personal en SIIGO, backups, y control de acceso."},
    {"id": 7, "nombre": "Servicios, infraestructura y aplicaciones", "descripcion": "Red segura, respaldo en la nube y antivirus centralizado."}
]

bsc_ti = [
    {"id": 1, "perspectiva": "Contribución al negocio", "objetivo": "Aumentar satisfacción del cliente mediante disponibilidad de sistemas", "metrica": "% de uptime > 98 %", "cumplimiento": 95},
    {"id": 2, "perspectiva": "Orientación al usuario", "objetivo": "Respuesta oportuna ante fallas TI", "metrica": "Tiempo medio de respuesta < 2 h", "cumplimiento": 85},
    {"id": 3, "perspectiva": "Excelencia operacional", "objetivo": "Mantener procesos seguros y auditables", "metrica": "Cumplimiento ISO 27001 y ANS", "cumplimiento": 70},
    {"id": 4, "perspectiva": "Orientación futura", "objetivo": "Capacitación continua y actualización tecnológica", "metrica": "100 % del personal formado en ciberseguridad", "cumplimiento": 60}
]

# Indicadores del SGIA con valores iniciales (simulados)
sgia_indicators = [
    {"id": 1, "name": "Precisión de predicciones IA", "metric": "% de aciertos en diagnósticos", "target": 0.90, "value": 0.88},
    {"id": 2, "name": "Cumplimiento ético", "metric": "% de decisiones transparentes", "target": 1.00, "value": 0.95},
    {"id": 3, "name": "Incidentes de seguridad IA", "metric": "Casos registrados", "target": 0, "value": 1},
    {"id": 4, "name": "Capacitación del personal", "metric": "% de empleados formados en IA responsable", "target": 1.00, "value": 0.60},
    {"id": 5, "name": "Revisión de modelos", "metric": "Actualizaciones por trimestre", "target": 1, "value": 0.30}
]

# Evaluación de cumplimiento ISO/IEC 42001 (inicial)
iso_evaluation = [
    {"id": 1, "requirement": "Política de IA responsable", "compliance": "Cumple", "evidence": "Documento aprobado por gerencia."},
    {"id": 2, "requirement": "Roles y responsabilidades", "compliance": "Cumple", "evidence": "Organigrama SGIA."},
    {"id": 3, "requirement": "Evaluación de riesgos IA", "compliance": "Cumple", "evidence": "Matriz de riesgos (MAGERIT extendida)."},
    {"id": 4, "requirement": "Transparencia y explicabilidad", "compliance": "Parcial", "evidence": "Se requiere capacitación al cliente."},
    {"id": 5, "requirement": "Supervisión humana", "compliance": "Cumple", "evidence": "Validación técnica previa a cada diagnóstico."}
]

# Rutas de la aplicación
@app.route('/')
def index():
    # Datos para gráficos del dashboard
    cumplimiento_iso = 75  # Porcentaje de cumplimiento
    
    # Datos para gráfico de niveles de riesgo
    niveles_riesgo = {
        'Muy Alto': 1,
        'Alto': 2,
        'Medio': 1,
        'Bajo': 0
    }
    
    # Datos para gráfico de estado de controles
    estado_controles = {
        'Cumple': 1,
        'No cumple': 1,
        'En progreso': 2
    }
    
    return render_template('index.html', cumplimiento_iso=cumplimiento_iso, 
                          niveles_riesgo=niveles_riesgo, estado_controles=estado_controles)

@app.route('/dashboard')
def dashboard():
    # Estadísticas para el dashboard
    stats = {
        'total_controles': len(controles),
        'porcentaje_cumplimiento': 65,
        'principios_implementados': 4,
        'porcentaje_principios': 80,
        'total_riesgos': len(riesgos),
        'porcentaje_riesgos_mitigados': 45,
        'acciones_pendientes': 8,
        'porcentaje_acciones_completadas': 60
    }
    
    return render_template('dashboard.html', stats=stats, riesgos=riesgos[:3])

@app.route('/controles_iso')
def controles_iso():
    return render_template('controles_iso.html', controles=controles)

@app.route('/actualizar_control/<int:id>', methods=['POST'])
def actualizar_control(id):
    # Simulación de actualización de control
    for control in controles:
        if control['id'] == id:
            control['estado'] = request.form.get('estado')
            control['observacion'] = request.form.get('observacion')
            control['responsable'] = request.form.get('responsable')
            break
    return redirect(url_for('controles_iso'))

@app.route('/matriz_riesgos')
def matriz_riesgos():
    return render_template('matriz_riesgos.html', riesgos=riesgos)

@app.route('/actualizar_riesgo/<int:id>', methods=['POST'])
def actualizar_riesgo(id):
    # Simulación de actualización de riesgo
    for riesgo in riesgos:
        if riesgo['id'] == id:
            riesgo['activo'] = request.form.get('activo')
            riesgo['amenaza'] = request.form.get('amenaza')
            riesgo['probabilidad'] = request.form.get('probabilidad')
            riesgo['impacto'] = request.form.get('impacto')
            riesgo['estado'] = request.form.get('estado')
            riesgo['controles'] = request.form.get('controles')
            
            # Actualizar nivel de riesgo basado en probabilidad e impacto
            if riesgo['probabilidad'] == 'Alta' and riesgo['impacto'] in ['Alto', 'Crítico']:
                riesgo['nivel'] = 'Muy Alto'
            elif riesgo['probabilidad'] == 'Media' and riesgo['impacto'] == 'Alto':
                riesgo['nivel'] = 'Alto'
            else:
                riesgo['nivel'] = 'Medio'
            
            break
    return redirect(url_for('matriz_riesgos'))

@app.route('/agregar_riesgo', methods=['POST'])
def agregar_riesgo():
    # Simulación de agregar nuevo riesgo
    nuevo_id = max([r['id'] for r in riesgos]) + 1
    
    # Determinar nivel de riesgo
    probabilidad = request.form.get('probabilidad')
    impacto = request.form.get('impacto')
    
    if probabilidad == 'Alta' and impacto in ['Alto', 'Crítico']:
        nivel = 'Muy Alto'
    elif probabilidad == 'Media' and impacto == 'Alto':
        nivel = 'Alto'
    else:
        nivel = 'Medio'
    
    nuevo_riesgo = {
        'id': nuevo_id,
        'activo': request.form.get('activo'),
        'amenaza': request.form.get('amenaza'),
        'probabilidad': probabilidad,
        'impacto': impacto,
        'nivel': nivel,
        'estado': request.form.get('estado'),
        'controles': request.form.get('controles')
    }
    
    riesgos.append(nuevo_riesgo)
    return redirect(url_for('matriz_riesgos'))

@app.route('/eliminar_riesgo/<int:id>')
def eliminar_riesgo(id):
    # Simulación de eliminación de riesgo
    global riesgos
    riesgos = [r for r in riesgos if r['id'] != id]
    return redirect(url_for('matriz_riesgos'))

@app.route('/principios_cobit')
def principios_cobit_view():
    return render_template('principios_cobit.html', principios=principios_cobit)

@app.route('/actualizar_principio/<int:id>', methods=['POST'])
def actualizar_principio(id):
    # Simulación de actualización de principio COBIT
    for principio in principios_cobit:
        if principio['id'] == id:
            principio['nivel'] = int(request.form.get('nivel'))
            principio['responsable'] = request.form.get('responsable')
            principio['acciones'] = request.form.get('acciones')
            break
    return redirect(url_for('principios_cobit'))

@app.route('/mapa_cobit')
def mapa_cobit():
    return render_template('mapa_cobit.html', 
                          principios=principios_cobit,
                          habilitadores=habilitadores_cobit)

@app.route('/bsc_ti')
def bsc_ti_view():
    return render_template('bsc_ti.html', bsc_items=bsc_ti)

@app.route('/reportes')
def reportes():
    # Página de reportes (pendiente de implementar)
    return "Página de reportes (pendiente de implementar)"

@app.route('/simulador')
def simulador():
    return render_template('simulador.html', 
                          activos=activos,
                          amenazas=amenazas,
                          vulnerabilidades=vulnerabilidades)

@app.route('/generar_reporte')
def generar_reporte():
    # En una implementación real, aquí se generaría un PDF
    # Para esta versión simplificada, solo mostraremos una página con los datos
    return render_template('reporte.html', 
                          riesgos=riesgos,
                          controles=controles,
                          bsc_items=bsc_ti,
                          plan_tratamiento=plan_tratamiento)

@app.route('/exportar_excel')
def exportar_excel():
    # Crear un DataFrame con los datos de riesgos
    df = pd.DataFrame(riesgos)
    
    # Crear un objeto BytesIO para guardar el Excel
    output = BytesIO()
    
    # Crear un ExcelWriter
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Matriz de Riesgos', index=False)
        
        # Crear hoja para controles
        df_controles = pd.DataFrame(controles)
        df_controles.to_excel(writer, sheet_name='Controles', index=False)
        
        # Crear hoja para BSC
        df_bsc = pd.DataFrame(bsc_ti)
        df_bsc.to_excel(writer, sheet_name='BSC TI', index=False)
    
    output.seek(0)
    
    return send_file(
        output,
        as_attachment=True,
        download_name='GovTech360_Reporte.xlsx',
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

@app.route('/iso_42001')
def iso_42001():
    return render_template('iso_42001.html')

# API: Indicadores SGIA actuales (sin simulación)
@app.route('/api/sgia_indicators')
def api_sgia_indicators():
    payload = {
        'timestamp': int(time.time()),
        'indicators': sgia_indicators
    }
    return jsonify(payload)

@app.route('/actualizar_ciclo_vida/<int:id>', methods=['POST'])
def actualizar_ciclo_vida(id):
    # Aquí se implementará la lógica para actualizar el ciclo de vida
    return redirect(url_for('iso_42001'))

@app.route('/api/iso_evaluation')
def api_iso_evaluation():
    return jsonify({"items": iso_evaluation})

@app.route('/actualizar_evaluacion_iso/<int:id>', methods=['POST'])
def actualizar_evaluacion_iso(id):
    data = request.get_json(silent=True) or request.form
    for item in iso_evaluation:
        if item["id"] == id:
            if "compliance" in data:
                item["compliance"] = data["compliance"]
            if "evidence" in data:
                item["evidence"] = data["evidence"]
            return jsonify({"updated": item})
    return jsonify({"error": "Requisito no encontrado"}), 404

@app.route('/actualizar_indicador_sgia/<int:id>', methods=['POST'])
def actualizar_indicador_sgia(id):
    data = request.get_json(silent=True) or request.form
    for ind in sgia_indicators:
        if ind["id"] == id:
            if "name" in data: ind["name"] = data["name"]
            if "metric" in data: ind["metric"] = data["metric"]
            if "target" in data:
                try:
                    ind["target"] = float(data["target"]) if str(data["target"]).replace('.', '', 1).isdigit() else ind["target"]
                except Exception:
                    pass
            if "value" in data:
                try:
                    # soportar enteros para incidentes, float para porcentajes/revisiones
                    val = float(data["value"])
                    if ind["id"] == 3:
                        val = max(0, int(round(val)))
                    elif ind["id"] in (1,2,4):
                        val = max(0.0, min(1.0, val))
                    elif ind["id"] == 5:
                        val = max(0.0, min(3.0, val))
                    ind["value"] = val
                except Exception:
                    pass
            return jsonify({"updated": ind})
    return jsonify({"error": "Indicador no encontrado"}), 404

if __name__ == '__main__':
    # Crear directorio de templates si no existe
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    app.run(debug=True)