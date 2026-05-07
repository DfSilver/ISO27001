const express = require('express');
const router = express.Router();
const securityObjectiveModel = require('../models/securityObjective');

/**
 * @route   GET /api/security-objectives
 * @desc    Get all security objectives
 * @access  Public
 */
router.get('/', (req, res) => {
  try {
    const objectives = securityObjectiveModel.getAllSecurityObjectives();
    res.json(objectives);
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
});

/**
 * @route   GET /api/security-objectives/:id
 * @desc    Get security objective by ID
 * @access  Public
 */
router.get('/:id', (req, res) => {
  try {
    const objective = securityObjectiveModel.getSecurityObjectiveById(req.params.id);
    
    if (!objective) {
      return res.status(404).json({ message: 'Security objective not found' });
    }
    
    res.json(objective);
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
});

/**
 * @route   POST /api/security-objectives
 * @desc    Create a new security objective
 * @access  Public
 */
router.post('/', (req, res) => {
  try {
    const { objective, alignment, controls } = req.body;
    
    // Validate required fields
    if (!objective || !alignment || !controls) {
      return res.status(400).json({ message: 'Please provide objective, alignment, and controls' });
    }
    
    const newObjective = securityObjectiveModel.createSecurityObjective(req.body);
    res.status(201).json(newObjective);
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
});

/**
 * @route   PUT /api/security-objectives/:id
 * @desc    Update a security objective
 * @access  Public
 */
router.put('/:id', (req, res) => {
  try {
    const updatedObjective = securityObjectiveModel.updateSecurityObjective(req.params.id, req.body);
    
    if (!updatedObjective) {
      return res.status(404).json({ message: 'Security objective not found' });
    }
    
    res.json(updatedObjective);
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
});

/**
 * @route   DELETE /api/security-objectives/:id
 * @desc    Delete a security objective
 * @access  Public
 */
router.delete('/:id', (req, res) => {
  try {
    const success = securityObjectiveModel.deleteSecurityObjective(req.params.id);
    
    if (!success) {
      return res.status(404).json({ message: 'Security objective not found' });
    }
    
    res.json({ message: 'Security objective deleted successfully' });
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
});

module.exports = router;