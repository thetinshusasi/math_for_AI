"""Plotting utilities for visualizing linear algebra concepts"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d


def plot_vector_2d(vector, origin=[0, 0], color="blue", label=None, ax=None):
    """
    Plot a 2D vector as an arrow.

    Args:
        vector: Vector components (2D)
        origin: Starting point of the vector
        color: Arrow color
        label: Vector label
        ax: Matplotlib axis object
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 8))

    ax.arrow(
        origin[0],
        origin[1],
        vector[0],
        vector[1],
        head_width=0.2,
        head_length=0.2,
        fc=color,
        ec=color,
        label=label,
    )
    ax.set_xlim(-1, max(vector[0], 1) + 1)
    ax.set_ylim(-1, max(vector[1], 1) + 1)
    ax.grid(True)
    ax.axhline(y=0, color="k", linewidth=0.5)
    ax.axvline(x=0, color="k", linewidth=0.5)
    ax.set_aspect("equal")
    if label:
        ax.legend()
    return ax


def plot_vectors_2d(vectors, origin=[0, 0], colors=None, labels=None, ax=None):
    """
    Plot multiple 2D vectors on the same plot.

    Args:
        vectors: List of vector components
        origin: Starting point
        colors: List of colors for each vector
        labels: List of labels for each vector
        ax: Matplotlib axis object
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(10, 10))

    if colors is None:
        colors = plt.cm.tab10(np.linspace(0, 1, len(vectors)))

    for i, vector in enumerate(vectors):
        color = colors[i]
        label = labels[i] if labels else f"v{i}"
        plot_vector_2d(vector, origin, color, label, ax)

    return ax


def plot_matrix_heatmap(matrix, title="Matrix Heatmap"):
    """
    Plot a matrix as a heatmap.

    Args:
        matrix: 2D numpy array
        title: Plot title
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    im = ax.imshow(matrix, cmap="viridis", aspect="auto")
    ax.set_title(title)
    fig.colorbar(im, ax=ax)
    return ax
