from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import cm


def _prepare_output_path(output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    return output_path


def plot_damped_oscillation(t, y, output_path):
    output_path = _prepare_output_path(output_path)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t, y, linewidth=2, label="y(t)")
    ax.set_title("Damped oscillation model")
    ax.set_xlabel("t")
    ax.set_ylabel("y(t)")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_damped_oscillation_check(t, y, envelope, output_path):
    output_path = _prepare_output_path(output_path)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t, y, linewidth=2, label="y(t)")
    ax.plot(t, envelope, "--", linewidth=1.5, label="E(t)")
    ax.plot(t, -envelope, "--", linewidth=1.5, label="-E(t)")
    ax.set_title("Damped oscillation check")
    ax.set_xlabel("t")
    ax.set_ylabel("y(t)")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_surface(x_grid, y_grid, z_grid, output_path):
    output_path = _prepare_output_path(output_path)

    fig = plt.figure(figsize=(8, 5.5))
    ax = fig.add_subplot(111, projection="3d")
    surface = ax.plot_surface(x_grid, y_grid, z_grid, cmap=cm.viridis, linewidth=0, antialiased=True)
    ax.set_title("Surface model: z = sin(x) * cos(y)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    fig.colorbar(surface, shrink=0.6, aspect=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)


def plot_surface_check(x_grid, y_grid, z_grid, output_path):
    output_path = _prepare_output_path(output_path)

    fig = plt.figure(figsize=(8, 5.5))
    ax = fig.add_subplot(111, projection="3d")
    surface = ax.plot_surface(x_grid, y_grid, z_grid, cmap=cm.viridis, linewidth=0, antialiased=True)
    ax.set_title("3D surface check")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    ax.view_init(elev=30, azim=45)
    fig.colorbar(surface, shrink=0.6, aspect=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)
