import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([17, 23, 38, 5])
y3 = np.array([13, 15, 20, 30])

title = dict(fontsize=25,
             family="Arial",
             fontweight="bold",
             color="#0b03fc")

labels = dict(fontsize=20,
              family="Arial",
              fontweight="bold",
              color="#2b8dfc")



plt.title("Class size", **title)

plt.xlabel("Year", **labels)

plt.ylabel("Students", **labels)


# pass in your list or numpy array into the .xticks() function to create better labels
plt.xticks(x)

plt.tick_params(axis="both",
                colors="#0519fa")



plt.plot(x,y1)
plt.plot(x,y2)
plt.plot(x,y3)


plt.subplots_adjust(left=0.14,
                    bottom=0.175)
plt.show()