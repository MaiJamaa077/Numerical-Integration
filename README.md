# Numerical-Methods-Engine

A Python-based computational toolkit for numerical integration, error analysis, and energy simulation.

## Overview
This repository contains a suite of numerical methods implemented from scratch in Python. It is designed to evaluate complex integrals, perform rigorous error analysis, and run energy simulations. The project demonstrates the translation of mathematical models into algorithmic logic, serving as a foundation for computational engineering tasks.

## The Engineering Problem
In structural and computational engineering, off-the-shelf software cannot always model highly specific physical interactions. Developing custom solvers for integration and error estimation is critical for understanding structural fatigue, energy loads, and system behavior under complex boundary conditions.

## Key Features
* **Numerical Integration**: Custom implementations of standard numerical integration techniques (e.g., Trapezoidal, Simpson's rules) built for precision.
* **Error Analysis**: Built-in modules to calculate and plot truncation and rounding errors, ensuring the mathematical reliability of the simulations.
* **Energy Simulation**: Application of the numerical engine to evaluate physical energy models (`EnergySimulation.py`).
* **Data Visualization**: Automated plotting and visual validation of mathematical functions and their integrated results.

## Technologies Used
* **Python 3.x**
* **NumPy / SciPy**: For vectorization and mathematical benchmarking.
* **Matplotlib**: For error distribution and function visualization.

## Architecture
The project is modularized into distinct operational layers:
1. `Function.py` & `GlobalConstant.py`: Defines the mathematical environments and boundary conditions.
2. `NumericalMethod.py` & `NumericalIntegration.py`: The core computational engine handling the iterative approximations.
3. `ErrorAnalysis.py`: Evaluates the delta between the numerical approximation and the analytical solution.
4. `MainSimulator.py` / `EnergySimulation.py`: The execution entry points applying the engine to specific physics problems.

## Future Improvements
* Refactoring the visualization layer to output interactive HTML plots (e.g., Plotly).
* Expanding the physics engine to handle multi-variable structural mechanics problems.
* Adding automated unit tests (PyTest) for standard mathematical benchmarks.

---
*Project Context: Originally developed as part of academic coursework on computational numerical methods and subsequently refined as an independent engineering toolkit.*
