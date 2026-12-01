"""Tests for linear algebra utilities"""

import numpy as np
import pytest
from src.linear_algebra import Vector, Matrix


class TestVector:
    """Test Vector class"""

    def test_vector_creation(self):
        """Test vector creation"""
        v = Vector([1, 2, 3])
        assert v.dimension == 3
        np.testing.assert_array_equal(v.components, [1, 2, 3])

    def test_vector_addition(self):
        """Test vector addition"""
        v1 = Vector([1, 2])
        v2 = Vector([3, 4])
        result = v1 + v2
        np.testing.assert_array_equal(result.components, [4, 6])

    def test_vector_subtraction(self):
        """Test vector subtraction"""
        v1 = Vector([5, 7])
        v2 = Vector([2, 3])
        result = v1 - v2
        np.testing.assert_array_equal(result.components, [3, 4])

    def test_vector_scalar_multiplication(self):
        """Test scalar multiplication"""
        v = Vector([1, 2, 3])
        result = v * 2
        np.testing.assert_array_equal(result.components, [2, 4, 6])

    def test_vector_dot_product(self):
        """Test dot product"""
        v1 = Vector([1, 2, 3])
        v2 = Vector([4, 5, 6])
        result = v1.dot(v2)
        assert result == 32  # 1*4 + 2*5 + 3*6

    def test_vector_magnitude(self):
        """Test vector magnitude"""
        v = Vector([3, 4])
        assert v.magnitude() == 5

    def test_vector_normalize(self):
        """Test vector normalization"""
        v = Vector([3, 4])
        normalized = v.normalize()
        assert np.isclose(normalized.magnitude(), 1.0)


class TestMatrix:
    """Test Matrix class"""

    def test_matrix_creation(self):
        """Test matrix creation"""
        m = Matrix([[1, 2], [3, 4]])
        assert m.shape == (2, 2)
        assert m.rows == 2
        assert m.cols == 2

    def test_matrix_addition(self):
        """Test matrix addition"""
        m1 = Matrix([[1, 2], [3, 4]])
        m2 = Matrix([[5, 6], [7, 8]])
        result = m1 + m2
        np.testing.assert_array_equal(result.data, [[6, 8], [10, 12]])

    def test_matrix_multiplication(self):
        """Test matrix multiplication"""
        m1 = Matrix([[1, 2], [3, 4]])
        m2 = Matrix([[5, 6], [7, 8]])
        result = m1 @ m2
        expected = np.array([[19, 22], [43, 50]])
        np.testing.assert_array_equal(result.data, expected)

    def test_matrix_transpose(self):
        """Test matrix transpose"""
        m = Matrix([[1, 2, 3], [4, 5, 6]])
        result = m.transpose()
        expected = np.array([[1, 4], [2, 5], [3, 6]])
        np.testing.assert_array_equal(result.data, expected)

    def test_matrix_determinant(self):
        """Test determinant calculation"""
        m = Matrix([[1, 2], [3, 4]])
        det = m.determinant()
        assert np.isclose(det, -2)

    def test_matrix_rank(self):
        """Test rank calculation"""
        m = Matrix([[1, 2], [3, 4]])
        rank = m.rank()
        assert rank == 2
