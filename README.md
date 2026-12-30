# Computational Physics

A collection of physics simulations, numerical experiments, and scientific data analysis notebooks developed as part of my studies in astroinformatics and scientific computing.

The repository explores physical modeling, numerical methods, data processing, and scientific visualization using Python.

## Projects

### Mechanics

- [Projectile Motion](mechanics/projectile_motion.py) — simulation of two-dimensional projectile motion under constant gravity.
- [Free Fall with Euler Methods](mechanics/free_fall_euler.ipynb) — numerical simulation of free fall under constant gravity using Euler methods.
- [Gravity and Orbits](mechanics/gravity_and_orbits.ipynb) — simulation of a star, a planet, and a massless test particle using REBOUND, including trajectory visualization and analysis of changes in orbital elements.

### Scientific Python

- [Synthetic Time Series Analysis](scientific-python/synthetic_time_series.ipynb) — generation and analysis of a synthetic periodic signal with Gaussian noise and missing observations, including data cleaning, residual analysis, RMSE calculation, and result validation.

## Technologies

- Python — scientific programming
- NumPy — numerical computing
- Pandas — data processing and analysis
- Matplotlib — scientific visualization
- REBOUND — gravitational N-body simulations
- JupyterLab — interactive scientific computing

## Getting Started

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run a simulation

```bash
python mechanics/projectile_motion.py
```

### Explore the notebooks

```bash
jupyter lab
```

## Project Status

An ongoing educational project focused on developing practical skills in computational physics, scientific computing, and astronomical data analysis.
