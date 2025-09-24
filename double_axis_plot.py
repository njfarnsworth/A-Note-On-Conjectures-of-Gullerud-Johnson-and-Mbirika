import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
# Example data
df = pd.read_csv("path_axes.csv")



# Use a seaborn style for a cleaner look
sns.set_style("white") 

# Create figure with two subplots stacked vertically
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

# First subplot: a (semimajor)
ax1.plot(df['Polynomial Degree'], df['a (semimajor)'], color='royalblue', marker='o', linewidth=1, markersize=3)
ax1.set_ylabel('Semi-major Axis Value', fontsize=10)
ax1.set_title('Semi-major Axis vs Polynomial Degree', fontsize=12)
ax1.grid(alpha=0.2)  # lighter grid lines



# Second subplot: b (semiminor)
ax2.plot(df['Polynomial Degree'], df['b (semiminor)'], color='tomato', marker='s', linewidth=1, markersize=3)
ax2.set_xlabel('Polynomial Degree', fontsize=12)
ax2.set_ylabel('Semi-minor Axis Value', fontsize=10)
ax2.grid(alpha=0.2)

# Improve spacing
plt.tight_layout()



plt.savefig("alternate_path_plot.png")
plt.show()