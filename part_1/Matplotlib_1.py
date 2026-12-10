import matplotlib.pyplot as plt
import numpy as np
'''Matplotlib: https://matplotlib.org/stable/'''

x_coords = np.array([0,4,6,8,12])
y_coords = np.array([0,86,77,100,150])
plt.plot(x_coords,y_coords, 'r+--', linewidth=2, markersize=20)



plt.show()
