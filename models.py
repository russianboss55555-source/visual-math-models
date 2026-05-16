import numpy as np


def damped_oscillation(t, amplitude=1.0, damping=0.25, frequency=2.0):
    """Return values of y(t) = A * exp(-b*t) * cos(w*t)."""
    return amplitude * np.exp(-damping * t) * np.cos(frequency * t)


def oscillation_envelope(t, amplitude=1.0, damping=0.25):
    """Return values of the exponential envelope E(t) = A * exp(-b*t)."""
    return amplitude * np.exp(-damping * t)


def surface_model(x, y):
    """Return values of z(x, y) = sin(x) * cos(y)."""
    return np.sin(x) * np.cos(y)


def create_surface_grid(x_min=-5.0, x_max=5.0, y_min=-5.0, y_max=5.0, points=120):
    x = np.linspace(x_min, x_max, points)
    y = np.linspace(y_min, y_max, points)
    x_grid, y_grid = np.meshgrid(x, y)
    z_grid = surface_model(x_grid, y_grid)
    return x_grid, y_grid, z_grid
