import matplotlib.pyplot as plt
import numpy as np

labels = [
    "Organized", "Confident", "Maths",
    "Study Hours", "Attention", "Focus"
]
num_vars = len(labels)

values = [7, 5, 6, 8, 4, 7]
values += values[:1]  # Close the loop

angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))

ax.plot(angles, values, color='blue', linewidth=2)
ax.fill(angles, values, color='skyblue', alpha=0.4)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels)

ax.set_yticks([2, 4, 6, 8, 10])
ax.set_ylim(0, 10)

plt.title("Character Insight")
plt.show()
