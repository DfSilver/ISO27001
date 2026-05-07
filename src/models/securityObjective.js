/**
 * Security Objective Model
 * Defines the structure for security objectives data aligned with ISO 27001:2022
 */

class SecurityObjective {
  constructor(id, objective, alignment, controls) {
    this.id = id;
    this.objective = objective;
    this.alignment = alignment;
    this.controls = controls;
  }
}

// Sample security objectives data based on the provided table
let securityObjectives = [
  new SecurityObjective(
    1, 
    "Garantizar la confidencialidad de la información de clientes y proveedores", 
    "Confidencialidad", 
    "A.5.15 Control de acceso basado en identidad, A.8.12 Cifrado de la información"
  ),
  new SecurityObjective(
    2, 
    "Asegurar la integridad de los sistemas y equipos de diagnóstico automotriz", 
    "Integridad", 
    "A.8.23 Gestión de la configuración, A.5.36 Seguridad de los servicios TIC"
  ),
  new SecurityObjective(
    3, 
    "Fortalecer la disponibilidad de los servicios y procesos críticos del taller", 
    "Disponibilidad", 
    "A.5.29 Planificación de la continuidad, A.5.30 Preparación para desastres"
  ),
  new SecurityObjective(
    4, 
    "Proteger la infraestructura física y los activos críticos", 
    "Confidencialidad, Integridad y Disponibilidad", 
    "A.7.4 Seguridad física y ambiental, A.7.10 Seguridad de equipos"
  ),
  new SecurityObjective(
    5, 
    "Reducir la exposición a incidentes de seguridad humanos", 
    "Confidencialidad e Integridad", 
    "A.6.3 Concienciación, educación y formación en seguridad"
  ),
  new SecurityObjective(
    6, 
    "Optimizar la gestión documental y trazabilidad de la información", 
    "Confidencialidad e Integridad", 
    "A.5.32 Gestión de la información documentada, A.5.33 Retención de la información"
  ),
  new SecurityObjective(
    7, 
    "Implementar un sistema de monitoreo y respuesta ante incidentes", 
    "Disponibilidad e Integridad", 
    "A.5.25 Registro de actividades, A.5.28 Gestión de incidentes de seguridad"
  )
];

// Get all security objectives
function getAllSecurityObjectives() {
  return securityObjectives;
}

// Get security objective by ID
function getSecurityObjectiveById(id) {
  return securityObjectives.find(objective => objective.id === parseInt(id));
}

// Create new security objective
function createSecurityObjective(objectiveData) {
  const newId = securityObjectives.length > 0 ? Math.max(...securityObjectives.map(o => o.id)) + 1 : 1;
  const newObjective = new SecurityObjective(
    newId,
    objectiveData.objective,
    objectiveData.alignment,
    objectiveData.controls
  );
  
  securityObjectives.push(newObjective);
  return newObjective;
}

// Update security objective
function updateSecurityObjective(id, objectiveData) {
  const index = securityObjectives.findIndex(objective => objective.id === parseInt(id));
  
  if (index === -1) return null;
  
  const updatedObjective = {
    ...securityObjectives[index],
    ...objectiveData
  };
  
  securityObjectives[index] = updatedObjective;
  return updatedObjective;
}

// Delete security objective
function deleteSecurityObjective(id) {
  const index = securityObjectives.findIndex(objective => objective.id === parseInt(id));
  
  if (index === -1) return false;
  
  securityObjectives.splice(index, 1);
  return true;
}

module.exports = {
  SecurityObjective,
  getAllSecurityObjectives,
  getSecurityObjectiveById,
  createSecurityObjective,
  updateSecurityObjective,
  deleteSecurityObjective
};