import pandas as pd
import matplotlib.pyplot as plt

# Run this script from the folder that contains iris.csv:
#   cd lecture14/code
#   python iris_plots.py
#
# Data source (download once, save next to this script):
#   https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv

# Load the sheet: 150 flowers, 3 species, 4 measurements in cm
df = pd.read_csv('iris.csv')
print(df.head())

# ---------------------------------------------------------------
# 1. Histogram: distribution of ONE column (petal length)
# ---------------------------------------------------------------
petal_length = df['petal_length']          # select a column

plt.hist(petal_length, bins=20)
plt.title('Iris Petal Lengths')
plt.xlabel('Petal length (cm)')
plt.ylabel('Number of flowers')
plt.savefig('iris_histogram.png')
plt.clf()   # clear the canvas so the next plot starts empty

# ---------------------------------------------------------------
# 2. Scatter plot: TWO columns, paired row by row
# ---------------------------------------------------------------
petal_width = df['petal_width']

plt.scatter(petal_length, petal_width)
plt.title('Petal Length vs Petal Width')
plt.xlabel('Petal length (cm)')
plt.ylabel('Petal width (cm)')
plt.savefig('iris_scatter.png')
plt.clf()

# Same plot, one color per species: filter the rows of each species first
setosa     = df[df['species'] == 'setosa']
versicolor = df[df['species'] == 'versicolor']
virginica  = df[df['species'] == 'virginica']

plt.scatter(setosa['petal_length'], setosa['petal_width'], label='setosa')
plt.scatter(versicolor['petal_length'], versicolor['petal_width'], label='versicolor')
plt.scatter(virginica['petal_length'], virginica['petal_width'], label='virginica')
plt.title('Petal Length vs Petal Width by Species')
plt.xlabel('Petal length (cm)')
plt.ylabel('Petal width (cm)')
plt.legend()
plt.savefig('iris_scatter_species.png')
plt.clf()

# ---------------------------------------------------------------
# 3. Bar plot: one value per category (average petal length per species)
# ---------------------------------------------------------------
setosa_avg     = setosa['petal_length'].mean()
versicolor_avg = versicolor['petal_length'].mean()
virginica_avg  = virginica['petal_length'].mean()

print("setosa:", setosa_avg)
print("versicolor:", versicolor_avg)
print("virginica:", virginica_avg)

species  = ['setosa', 'versicolor', 'virginica']
averages = [setosa_avg, versicolor_avg, virginica_avg]

plt.bar(species, averages)
plt.title('Average Petal Length by Species')
plt.xlabel('Species')
plt.ylabel('Average petal length (cm)')
plt.savefig('iris_bar.png')
plt.clf()

# Shortcut: groupby does "filter each species, then average" in one line
# (Excel: Pivot Table, Rows = species, Values = Average of petal_length)
averages_shortcut = df.groupby('species')['petal_length'].mean()
print(averages_shortcut)

print("Saved: iris_histogram.png, iris_scatter.png, iris_scatter_species.png, iris_bar.png")
