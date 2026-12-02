import numpy as np, matplotlib.pyplot as plt

x, y = [2, 3, 5, 7, 9], [10, 20, 30, 40, 50]
plt.scatter(x, y, s=150, marker=(8, 2, 0), c="blue")
plt.plot(x, np.polyval(np.polyfit(x, y, 1), x), "k")
plt.show()
