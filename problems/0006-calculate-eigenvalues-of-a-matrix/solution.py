import math

def calculate_eigenvalues(matrix: list[list[float]]) -> list[float]:
    a, b = matrix[0]
    c, d = matrix[1]
    trace = a + d
    determinant = a * d - b * c
    discriminant = trace ** 2 - 4 * determinant
    eigenvalue_1 = (trace + math.sqrt(discriminant)) / 2
    eigenvalue_2 = (trace - math.sqrt(discriminant)) / 2
    return sorted([eigenvalue_1, eigenvalue_2], reverse=True)