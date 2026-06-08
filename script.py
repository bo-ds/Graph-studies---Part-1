import matplotlib.pyplot as plt
import seaborn as sns

# Example data for all charts
x = [1, 2, 3, 4, 5]
y = [5, 7, 8, 7, 6]
data = [1, 2, 2, 3, 3, 3, 4, 4, 5]
heatmap_data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Scatter plot
plt.figure(figsize=(10, 6))
plt.scatter(x, y)
plt.title('Scatter Plot')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.show()

# Histogram
plt.figure(figsize=(10, 6))
plt.hist(data, bins=5)
plt.title('Histogram')
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.show()

# Boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(data=data)
plt.title('Boxplot')
plt.show()

# Violin Plot
plt.figure(figsize=(10, 6))
sns.violinplot(data=data)
plt.title('Violin Plot')
plt.show()

# Swarmplot
plt.figure(figsize=(10, 6))
sns.swarmplot(data=data)
plt.title('Swarmplot')
plt.show()

# Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(heatmap_data, annot=True)
plt.title('Heatmap')
plt.show()