# GovTech360 - Plataforma de Auditoría ISO 27001

GovTech360 es una solución integral diseñada para facilitar la auditoría, gestión y cumplimiento de la norma internacional de seguridad de la información **ISO 27001:2022**. Esta plataforma permite a las organizaciones automatizar el seguimiento de riesgos, controles y objetivos de seguridad.

## Componentes del Proyecto

La plataforma se divide en tres herramientas especializadas:

1. **Dashboard Web (GovTech360)**:
   - Visualización de cumplimiento ISO 27001 en tiempo real.
   - Gestión interactiva de la Matriz de Riesgos (Metodología MAGERIT).
   - Seguimiento de Controles de Seguridad.
   - Alineación con marcos de trabajo COBIT 5 y Balanced Scorecard (BSC).

2. **Gestión de Objetivos de Seguridad**:
   - Aplicación para definir y monitorear objetivos específicos de seguridad.
   - Alineación directa con la tríada CIA (Confidencialidad, Integridad y Disponibilidad).
   - Mapeo con controles CIS (Center for Internet Security).

3. **Indicadores de Progreso y Eficacia SGSI**:
   - Monitoreo de indicadores basados en el marco NIST CSF.
   - Gráficos interactivos de cumplimiento y desempeño.

## Estructura de Ramas (Git Flow)

Para una gestión profesional del desarrollo, el repositorio utiliza la siguiente estructura de ramas:

- **main**: Contiene únicamente el **ejecutable (.exe)** listo para producción. No contiene código fuente.
- **Development**: Rama principal de desarrollo donde reside el código fuente completo.
- **Feature**: Utilizada para el desarrollo de nuevas funcionalidades específicas.
- **Release**: Rama de preparación para versiones estables antes de pasar a producción.

## Requisitos del Sistema

- **Para el ejecutable**: Windows 10/11.
- **Para desarrollo**:
  - Python 3.10 o superior.
  - Librerías: Flask, Pandas, Plotly, Matplotlib, OpenPyXL.

## Instalación y Uso (Desarrollo)

1. Clonar el repositorio en la rama `Development`.
2. Crear y activar un entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Instalar dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
4. Ejecutar la plataforma web:
   ```powershell
   python govtech360.py
   ```

## Licencia

Este proyecto es para uso exclusivo en auditorías de seguridad de la información bajo el estándar ISO 27001.
