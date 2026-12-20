import numpy as np
import matplotlib.pyplot as plt

v_0 = 20.0
angle = np.radians(45.0)
g = 1.62
h_0 = 0.0

v_x = np.cos(angle)*v_0
v_y = np.sin(angle)*v_0

t_x = (v_0 * np.sin(angle) * 2.0) / g

t = np.linspace(0, t_x, 200)

x = v_x * t
y = v_y * t - g * t**2 / 2

plt.plot(x, y)
plt.show()