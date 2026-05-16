import numpy as np

from models import create_surface_grid, damped_oscillation, oscillation_envelope
from visualization import (
    plot_damped_oscillation,
    plot_damped_oscillation_check,
    plot_surface,
    plot_surface_check,
)


def main():
    amplitude = 1.0
    damping = 0.18
    frequency = 2.5

    t = np.linspace(0, 20, 1000)
    y = damped_oscillation(t, amplitude=amplitude, damping=damping, frequency=frequency)
    envelope = oscillation_envelope(t, amplitude=amplitude, damping=damping)

    plot_damped_oscillation(t, y, "results/damped_oscillation_2d.png")
    plot_damped_oscillation_check(t, y, envelope, "results/damped_oscillation_check.png")

    x_grid, y_grid, z_grid = create_surface_grid(-5, 5, -5, 5, points=160)
    plot_surface(x_grid, y_grid, z_grid, "results/surface_3d.png")
    plot_surface_check(x_grid, y_grid, z_grid, "results/surface_3d_check.png")


if __name__ == "__main__":
    main()
