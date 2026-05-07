# Motorcycle API & Security Objectives App

Este proyecto contiene dos componentes:

1. Una API REST para datos de motocicletas que clasifica las motocicletas por Nombre, Modelo, Marca y Velocidad.
2. Una aplicación de escritorio para gestionar Objetivos de Seguridad alineados con ISO 27001:2022.

## Project Structure

```
├── src/
│   ├── index.js                  # Main API entry point
│   ├── models/
│   │   ├── motorcycle.js         # Motorcycle data model
│   │   └── securityObjective.js   # Security objective data model
│   └── routes/
│       ├── motorcycles.js        # API routes for motorcycles
│       └── securityObjectives.js  # API routes for security objectives
├── security_objectives_app.py     # Python desktop app for security objectives
├── requirements.txt               # Python dependencies
├── package.json                   # Node.js dependencies
└── README.md
```

## API Endpoints

### Get all motorcycles
```
GET /api/motorcycles
```

### Get motorcycle by ID
```
GET /api/motorcycles/:id
```

### Create a new motorcycle
```
POST /api/motorcycles
```
Request body:
```json
{
  "name": "Ninja",
  "model": "2023",
  "brand": "Kawasaki",
  "velocity": 300
}
```

### Update a motorcycle
```
PUT /api/motorcycles/:id
```
Request body (include only fields to update):
```json
{
  "velocity": 320
}
```

### Delete a motorcycle
```
DELETE /api/motorcycles/:id
```

## Security Objectives App

La aplicación de Objetivos de Seguridad es una herramienta de escritorio desarrollada en Python con Tkinter que permite gestionar los objetivos específicos de la política de seguridad alineados con el modelo CIA y la norma ISO 27001:2022.

### Características

- Visualización de objetivos de seguridad en formato tabular
- Adición, edición y eliminación de objetivos
- Clasificación por alineación CIA (Confidencialidad, Integridad, Disponibilidad)
- Asociación con controles específicos de ISO 27001:2022
- Guardado y carga de datos en formato JSON

### Requisitos

- Python 3.6 o superior
- Tkinter (incluido en la mayoría de instalaciones de Python)

### Ejecución

```
pip install -r requirements.txt
python security_objectives_app.py
```

## Installation

1. Clone the repository
2. Install dependencies:
   ```
   npm install
   ```
3. Start the server:
   ```
   npm start
   ```
   Or for development with auto-reload:
   ```
   npm run dev
   ```

## Data Model

Each motorcycle has the following properties:

- **id**: Unique identifier (auto-generated)
- **name**: Name of the motorcycle
- **model**: Model year
- **brand**: Manufacturer brand
- **velocity**: Maximum velocity in km/h