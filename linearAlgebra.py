import numpy as np

print("\n---- Linear Algebra ----")

matrixA = np.array([[1, 2], [3, 4]])
matrixB = np.array([[5, 6], [7, 8]])

print("Matrix Multiplication:\n", np.dot(matrixA, matrixB))
print("Determinant of matrixA:", np.linalg.det(matrixA))
