import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv('path_errors.csv', header=None, names=['Polynomial Degree', 'RMSE Error'])


# Select the first 1000 rows
df_subset = df.iloc[1:1001]

df_subset['Polynomial Degree'] = pd.to_numeric(df_subset['Polynomial Degree'], errors='coerce')
df_subset['RMSE Error'] = pd.to_numeric(df_subset['RMSE Error'], errors='coerce')

print(df_subset['Polynomial Degree'])
print(df_subset['RMSE Error'])

# Create the plot
plt.figure(figsize=(8, 5))
plt.plot(df_subset['Polynomial Degree'], df_subset['RMSE Error'])
plt.xlabel('Polynomial Degree')
plt.ylabel('RMSE Error')
plt.title('RMSE Error for First 1000 Polynomials')
plt.grid(alpha=0.2)
plt.savefig('plot.png')
plt.close()