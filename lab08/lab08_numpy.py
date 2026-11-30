import numpy as np
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.identity(3)
print(hours)
print(hours.shape)
print(hours.ndim)
print(hours.size)
print(hours.dtype)


print(hours[2])
print(hours[-1])
print(hours[2:6])
print(hours[::2])
print(hours[::-1])


temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])
print(temperatures.shape)
print(temperatures.ndim)
print(temperatures.size)
print(temperatures[1, 2])
print(temperatures[0])
print(temperatures[:, -1])
print(temperatures[:2, 1:])
print(temperatures[0:2, 1:3])




matrix = np.arange(1, 26).reshape(5, 5)

print(matrix[:3], matrix[:3].shape)
print(matrix[-2:], matrix[-2:].shape)
print(matrix[:, :2], matrix[:, :2].shape)
print(matrix[1:4, 2:5], matrix[1:4, 2:5].shape)
print(matrix[-2:, -2:], matrix[-2:, -2:].shape)



changed_hours = hours.copy()
#copy нужен чтобы не потерять исходные значения массива
changed_hours[2:5] = 99
changed_hours[1::2] = -1
print(changed_hours)
print(hours)
changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print(changed_matrix)
print(matrix)

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print(numbers.shape)
print(table.shape)
print(transposed.shape)
# reshape(5, 3) вызовет ошибку потому что нужно 15 элементов в у нас всего 12



