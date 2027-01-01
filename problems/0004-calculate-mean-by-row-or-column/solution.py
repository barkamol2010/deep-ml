import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.asarray(matrix, dtype=float)
    if mode == 'row':
        means = matrix.mean(axis=1)
    else:
        means = matrix.mean(axis=0)
    return means.tolist()