"""Vector operations and utilities"""

import numpy as np


class Vector:
    """A simple vector class for linear algebra operations"""

    def __init__(self, components):
        """
        Initialize a vector.

        Args:
            components: List or numpy array of vector components
        """
        self.components = np.array(components, dtype=float)
        self.dimension = len(self.components)

    def __repr__(self):
        return f"Vector({self.components.tolist()})"

    def __add__(self, other):
        """Add two vectors"""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have the same dimension")
        return Vector(self.components + other.components)

    def __sub__(self, other):
        """Subtract two vectors"""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have the same dimension")
        return Vector(self.components - other.components)

    def __mul__(self, scalar):
        """Multiply vector by scalar"""
        return Vector(self.components * scalar)

    def __rmul__(self, scalar):
        """Right multiply vector by scalar"""
        return self.__mul__(scalar)

    def dot(self, other):
        """Compute dot product with another vector"""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have the same dimension")
        return np.dot(self.components, other.components)

    def magnitude(self):
        """Compute the magnitude (length) of the vector"""
        return np.linalg.norm(self.components)

    def normalize(self):
        """Return a normalized (unit) vector"""
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize zero vector")
        return Vector(self.components / mag)
