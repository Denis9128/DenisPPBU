import numpy as np

nums = np.array([2.33,3.44,4.55])
print(type(nums))
print(nums.shape) # количество элементов
print(nums.ndim) # Число измерений
print(nums.size)

scalar = np.array(2.33)
print(scalar.shape)
print(scalar.ndim)

mat = np.array([[2.33,3.44,4.55,35.88],[5.66,6.77,7.88,8.77]])
print(mat.shape) # количество элементов
print(mat.ndim) # Число измерений