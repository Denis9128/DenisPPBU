import numpy as np
'''NumPy: https://numpy.org/doc/stable/'''

nums = np.array([2.33,3.44,4.55])
print(type(nums))
print(nums.shape) # количество элементов
print(nums.ndim) # Число измерений
print(nums.size)
print("**************************")

scalar = np.array(2.33)
print(scalar.shape)
print(scalar.ndim)
print("**************************")

mat = np.array([[2.33,3.44,4.55,35.88],[5.66,6.77,7.88,8.77]])
print(mat.shape) # количество элементов
print(mat.ndim) # Число измерений

# Изменение формы (размерности) массивов
mat = np.array([[2,3,4],[5,6,7],[8,9,10],[11,12,13]])
print(mat)
print(mat.shape) # количество элементов
print('****************')

mat = mat.reshape(12)
print(mat)
print(mat.shape) # количество элементов
print('****************')

mat = mat.reshape((6,2))
print(mat)
print(mat.shape) # количество элементов
print('****************')


# Транспонирование массивов
mat = np.array([[2,3,4],[5,6,7],[8,9,10],[11,12,13]])
print(mat.shape)
print(mat)
print('****************')
mat = mat.T
print(mat.shape)
print(mat)


# Векторизация
nums = np.arange(1500)
print(nums)
print(np.sum(nums))

# Умножение матриц
print("****************Умножение матриц************")
mat_A = np.array([[2,3,4],[5,6,7]])
mat_B = np.array([[1,2],[3,4],[5,6]])


print(mat_A)
print(mat_A.shape)
print("****************")

# Evyj;tybt vfnhbw
print(mat_B)
print(mat_B.shape)
print("****************")

print(mat_A@mat_B) #произведение (результат умножения) двух матриц, если они совместимы, то есть если количество столбцов первой матрицы равно количеству строк второй матрицы.


# Генерация чисел
print("*******Генерация чисел*********")
nums = np.arange(2,15000,5)  # arange(start, stop, step). Эта функция создает одномерный массив чисел, равномерно расположенных в интервале заданных значений
print(nums)
print(np.sum(nums))
print("****************1")
nums = np.linspace(1,10,5) # linspace(start, stop, num). Эта функция создает одномерный массив из num равноотстоящих друг от друга чисел в диапазоне, заданном значениями start и stop
print(nums)
print(np.sum(nums))
print("****************")
nums = np.random.rand(5,3) # random.rand(shape). Эта функция заполняет массив заданной формы случайными числами из равномерного распределения на интервале от 0 до 1;
print(nums)
print("****************")
nums = np.random.randn(5,3) # random.randn(shape). Эта функция заполняет массив заданной формы случайными числами из стандартного нормального распределения;
print(nums)
print("****************")
nums = np.zeros((20,20)) #zeros(shape). Эта функция создает массив нулей заданной формы, где shape — целое число или кортеж. Также можно указать нужный тип данных;
print(nums)

print("****************")
nums = np.ones((20,20)) #ones(shape). Эта функция создает массив единиц заданной формы, где форма — это целое число или кортеж. Также можно указать нужный тип данных.
print(nums)







