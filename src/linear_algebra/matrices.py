"""Matrix operations and utilities"""

import numpy as np


class Matrix:
    """A simple matrix class for linear algebra operations"""

    def __init__(self, data):
        """
        Initialize a matrix.

        Args:
            data: 2D list or numpy array
        """
        self.data = np.array(data, dtype=float)
        if len(self.data.shape) != 2:
            raise ValueError("Input must be 2-dimensional")
        self.rows, self.cols = self.data.shape

    def __repr__(self):
        return f"Matrix({self.rows}x{self.cols})\n{self.data}"

    def __add__(self, other):
        """Add two matrices"""
        if self.shape != other.shape:
            raise ValueError("Matrices must have the same shape")
        return Matrix(self.data + other.data)

    def __sub__(self, other):
        """Subtract two matrices"""
        if self.shape != other.shape:
            raise ValueError("Matrices must have the same shape")
        return Matrix(self.data - other.data)

    def __mul__(self, scalar):
        """Multiply matrix by scalar"""
        return Matrix(self.data * scalar)

    def __rmul__(self, scalar):
        """Right multiply matrix by scalar"""
        return self.__mul__(scalar)

    def __matmul__(self, other):
        """Matrix multiplication using @ operator"""
        if self.cols != other.rows:
            raise ValueError(
                f"Cannot multiply {self.shape} with {other.shape} matrices"
            )
        return Matrix(np.dot(self.data, other.data))

    @property
    def shape(self):
        """Return the shape of the matrix"""
        return (self.rows, self.cols)

    def transpose(self):
        """Return the transpose of the matrix"""
        return Matrix(self.data.T)

    def determinant(self):
        """Compute the determinant of the matrix"""
        if self.rows != self.cols:
            raise ValueError("Determinant only defined for square matrices")
        return np.linalg.det(self.data)

    def inverse(self):
        """Compute the inverse of the matrix"""
        if self.rows != self.cols:
            raise ValueError("Inverse only defined for square matrices")
        return Matrix(np.linalg.inv(self.data))

    def trace(self):
        """Compute the trace of the matrix"""
        if self.rows != self.cols:
            raise ValueError("Trace only defined for square matrices")
        return np.trace(self.data)

    def rank(self):
        """Compute the rank of the matrix"""
        return np.linalg.matrix_rank(self.data)

    def eigenvalues_eigenvectors(self):
        """
        Compute eigenvalues and eigenvectors.

        Returns:
            Tuple of (eigenvalues, eigenvectors)
        """
        if self.rows != self.cols:
            raise ValueError("Eigenvalues only defined for square matrices")
        eigenvalues, eigenvectors = np.linalg.eig(self.data)
        return eigenvalues, eigenvectors
