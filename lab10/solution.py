import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    table = np.arange(rows * columns).reshape(rows, columns)
    return table.tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    part = arr[row_start:row_stop, column_start:column_stop]
    return part.tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    mat = np.array(matrix)
    vec = np.array(vector)
    result = mat @ vec
    return result.tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    a = np.array(left)
    b = np.array(right)
    result = a @ b
    return result.tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.array(matrix)
    return arr.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.array(matrix)
    b = np.array(vector)
    x = np.linalg.solve(a, b)
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    result = arr.mean(axis=-1)
    return result.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    a = np.array(first)
    b = np.array(second)
    dist = np.linalg.norm(a - b)
    return round(float(dist), 6)
