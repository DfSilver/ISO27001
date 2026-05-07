const express = require('express');
const cors = require('cors');
const motorcycleRoutes = require('./routes/motorcycles');
const securityObjectiveRoutes = require('./routes/securityObjectives');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Routes
app.use('/api/motorcycles', motorcycleRoutes);
app.use('/api/security-objectives', securityObjectiveRoutes);

// Root route
app.get('/', (req, res) => {
  res.json({ message: 'Welcome to Motorcycle API' });
});

// Start server
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});