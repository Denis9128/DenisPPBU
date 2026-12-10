import matplotlib.pyplot as plt
import numpy as np
'''Matplotlib: https://matplotlib.org/stable/'''

x_coords = np.array([0,4,6,8])
y_coords_1 = np.array([0,86,77,100])
y_coords_2 = np.array([0,46,57,40])

# Подграфики, 1 ряд, 2 столбца
plt.subplots(1,2)
plt.plot(x_coords,y_coords_1,'r+--')

plt.subplot(1,2,1)
plt.plot(x_coords,y_coords_2,'g+--')

plt.show()