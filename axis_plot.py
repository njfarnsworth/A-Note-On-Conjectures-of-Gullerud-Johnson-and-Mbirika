import pandas as pd
import matplotlib.pyplot as plt

# Suppose your data is in a CSV file
df = pd.read_csv("path_axes.csv")

# Plot both 'a (semimajor)' and 'b (semiminor)' against 'Polynomial Degree'
plt.figure(figsize=(10,6))
plt.plot(df['Polynomial Degree'], df['a (semimajor)'], label='Semi-major Axis Value', color='blue')
plt.plot(df['Polynomial Degree'], df['b (semiminor)'], label='Semi-minor Axis Value', color='red')

# Add labels and title
plt.xlabel('Polynomial Degree')
plt.ylabel('Axis Value')
plt.title('Semi-major and Semi-minor Axis Values')
plt.legend()
plt.grid(alpha=0.2)
plt.savefig('path_axes_plot.png')
plt.show()
