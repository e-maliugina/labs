"""Program Name: Lab15-emaliugina-1.py
   Author: Elizaveta Maliugina
   Purpose: Uses matplotlib to plot a spiral
   Starter Code: None
   Date: 12/18/2026"""

import matplotlib.pyplot as plt
import math

x_values = []
y_values = []

for degree in range(0, 1081, 2):
    radian = math.radians(degree)
    radius = radian * 0.5
    
    x = radius * math.cos(radian)
    y = radius * math.sin(radian)
    
    x_values.append(x)
    y_values.append(y)

plt.plot(x_values, y_values, color='purple', linestyle='--', linewidth=2.5)

plt.title("Archimedean Spiral")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.grid(True)
plt.axis('equal')

plt.savefig("my_spiral.png")
