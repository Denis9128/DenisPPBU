import matplotlib.pyplot as plt
'''Matplotlib: https://matplotlib.org/stable/'''

city = ['Chennai','Dubai','Delaware','Kolkata','London', 'Tokyo']
summer_tmp = [45,36,18,22,20,17]
winter_tmp = [14,18,5,13,-10,-5]
plt.grid()
plt.title("Sum & Winter")
plt.plot(city,summer_tmp)
plt.plot(city,winter_tmp)
plt.xlabel("City")
plt.ylabel("Temperature")

plt.show()
