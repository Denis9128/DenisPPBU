import matplotlib.pyplot as plt
import numpy as np

def sigmond(f):
    return 1/(1+np.exp(-f))

f = np.linspace(-10,10,50)
print(f)

# g = np.round(sigmond(f),3)
# print(g)

# plt.plot(f,g)
# plt.xlabel('f')
# plt.ylabel('g(sigmoid)')

g = np.tanh(f)
print(g)

plt.plot(f,g)
plt.xlabel('f')
plt.ylabel('g(tanh)')


plt.show()