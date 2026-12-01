
---
*© 2026 Levent Albayrak. Distributed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).*

# Real Data Example — Iris Flowers


## Table of Contents
1. [The Iris Data Set](#1-the-iris-data-set)
2. [Getting the Data](#2-getting-the-data)
3. [Loading the Sheet](#3-loading-the-sheet)
4. [Histogram — Distribution of Petal Length](#4-histogram--distribution-of-petal-length)
5. [Scatter Plot — Petal Length vs Petal Width](#5-scatter-plot--petal-length-vs-petal-width)
6. [Scatter Plot — One Color per Species](#6-scatter-plot--one-color-per-species)
7. [Histogram — One Color per Species](#7-histogram--one-color-per-species)
8. [Box Plot — Petal Length per Species](#8-box-plot--petal-length-per-species)
9. [Pandas vs Excel — Summary](#9-pandas-vs-excel--summary)

---

## 1. The Iris Data Set

The examples in `pandas_matplotlib.md` use tiny made-up lists. Now we use a real data set: the famous **Iris flower data set**. A botanist measured 150 iris flowers from three species: *setosa*, *versicolor* and *virginica*. For every flower there are four measurements in centimeters: sepal length, sepal width, petal length and petal width.

Think of it as one Excel sheet with 150 rows (one per flower) and 5 columns.

The full runnable script is `code/iris_plots.py`.

---

## 2. Getting the Data

Download the file once and save it as `iris.csv` in the same folder as your script:

https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv

(A copy is already in `code/iris.csv`.) The first lines look like this:

```
sepal_length,sepal_width,petal_length,petal_width,species
5.1,3.5,1.4,0.2,setosa
4.9,3.0,1.4,0.2,setosa
4.7,3.2,1.3,0.2,setosa
```

The first line is the header (the column names), like row 1 in Excel. Every other line is one flower.

---

## 3. Loading the Sheet

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('iris.csv')
print(df.head())
```

Output:
```
   sepal_length  sepal_width  petal_length  petal_width species
0           5.1          3.5           1.4          0.2  setosa
1           4.9          3.0           1.4          0.2  setosa
2           4.7          3.2           1.3          0.2  setosa
3           4.6          3.1           1.5          0.2  setosa
4           5.0          3.6           1.4          0.2  setosa
```

**In Excel:** this is *File → Open → iris.csv*. `df` is the whole sheet, and `df.head()` is looking at the first 5 rows.

This is a real CSV file (comma-separated), so you do **not** need `sep='\t'` as you did for the TSV file in `pandas_matplotlib.md`.

> **Common gotcha — file not found:** `pd.read_csv('iris.csv')` looks for the file in the folder you are **running Python from**, not necessarily the folder the script is in. `cd` into the folder that holds `iris.csv` before running the script (see lecture 8, *Paths and Running Scripts*).

> **Common gotcha — plots drawing on top of each other:** Matplotlib keeps drawing on the same canvas until you clear it. When a script makes several plots, call `plt.clf()` (clear figure) after each `plt.savefig(...)`. Otherwise the second image also contains the first plot.

---

## 4. Histogram — Distribution of Petal Length

Question: *"What petal lengths did we see, and how often?"* That is one column with many observations, so we use a **histogram**.

```python
petal_length = df['petal_length']   # select one column

plt.hist(petal_length, bins=20)
plt.title('Iris Petal Lengths')
plt.xlabel('Petal length (cm)')
plt.ylabel('Number of flowers')
plt.savefig('iris_histogram.png')
plt.clf()
```

Result (`iris_histogram.png`):

![Histogram of iris petal lengths](images/iris_histogram.png)

**In Excel:** `df['petal_length']` is clicking the column header to select column C. `plt.hist(...)` is *Insert → Chart → Histogram* with that column selected. `bins=20` is like setting *Number of bins = 20* in the axis options.

**What you see:** two separate peaks. There is a tall, narrow peak around 1.5 cm and a wide one around 4–6 cm, with a gap between 2 and 3 cm where there are no flowers at all. This is the "hidden groups" idea from the highway-speed example in `plots.md`: the histogram shows at least two kinds of flowers, and we never told it about species. We will find out which ones in the next plot.

---

## 5. Scatter Plot — Petal Length vs Petal Width

Question: *"Do flowers with longer petals also have wider petals?"* That is two measurements of the same flower, so we use a **scatter plot**.

```python
petal_width = df['petal_width']

plt.scatter(petal_length, petal_width)
plt.title('Petal Length vs Petal Width')
plt.xlabel('Petal length (cm)')
plt.ylabel('Petal width (cm)')
plt.savefig('iris_scatter.png')
plt.clf()
```

Result (`iris_scatter.png`):

![Scatter plot of petal length vs petal width](images/iris_scatter.png)

**In Excel:** select columns C and D together, then *Insert → Scatter*. Row 2 becomes one dot, row 3 another dot, and so on. Pandas pairs the two columns row by row in exactly the same way.

**What you see:** the dots go up and to the right. Longer petals come with wider petals.

---

## 6. Scatter Plot — One Color per Species

Now we want each species in its own color. In Excel you would use **AutoFilter** on the species column: show only *setosa*, then only *versicolor*, then only *virginica*. In Pandas this is the filtering from `pandas_matplotlib.md` section 9:

```python
setosa     = df[df['species'] == 'setosa']
versicolor = df[df['species'] == 'versicolor']
virginica  = df[df['species'] == 'virginica']
```

How to read `df[df['species'] == 'setosa']`:
1. `df['species']` selects the species column.
2. `== 'setosa'` checks every row and gives `True` or `False` for each one.
3. `df[...]` keeps only the rows that are `True`.

Each of `setosa`, `versicolor` and `virginica` is now a smaller sheet with only 50 rows, like the result of an AutoFilter. You can select columns from it in the same way:

```python
plt.scatter(setosa['petal_length'], setosa['petal_width'], label='setosa')
plt.scatter(versicolor['petal_length'], versicolor['petal_width'], label='versicolor')
plt.scatter(virginica['petal_length'], virginica['petal_width'], label='virginica')

plt.title('Petal Length vs Petal Width by Species')
plt.xlabel('Petal length (cm)')
plt.ylabel('Petal width (cm)')
plt.legend()                       # the box that explains the colors
plt.savefig('iris_scatter_species.png')
plt.clf()
```

Result (`iris_scatter_species.png`):

![Scatter plot of petal length vs petal width, colored by species](images/iris_scatter_species.png)

Calling `plt.scatter` three times before saving draws three groups of dots on the same plot. Matplotlib gives each call a different color automatically. `label=` names each group, and `plt.legend()` shows those names.

**In Excel:** this is a scatter chart with three *series*, one per species (*Select Data → Add Series*).

**What you see:** three clusters. Setosa sits alone in the bottom-left corner (small petals). Versicolor and virginica are close together and overlap a little. This explains the histogram: the small peak was setosa, and the big peak was the other two species mixed together.

---

## 7. Histogram — One Color per Species

The histogram in section 4 showed two peaks, and the scatter plot in section 6 told us why. Now we put the species colors on the histogram too. We reuse the three filtered sheets from section 6 and draw one histogram per species on the same plot:

```python
plt.hist(setosa['petal_length'], bins=24, range=(1, 7), alpha=0.5, label='setosa')
plt.hist(versicolor['petal_length'], bins=24, range=(1, 7), alpha=0.5, label='versicolor')
plt.hist(virginica['petal_length'], bins=24, range=(1, 7), alpha=0.5, label='virginica')

plt.title('Iris Petal Lengths by Species')
plt.xlabel('Petal length (cm)')
plt.ylabel('Number of flowers')
plt.legend()
plt.savefig('iris_histogram_species.png')
plt.clf()
```

It works like the colored scatter: three `plt.hist` calls before saving give three colors on one plot. Two new options:
- `range=(1, 7)` gives **all three histograms the same bins**: 24 bins from 1 cm to 7 cm, each 0.25 cm wide. Without it, each species picks its own bins from its own smallest and largest value. The bars would have different widths and would not line up.
- `alpha=0.5` makes the bars **50% see-through**, so where two species overlap you can still see both. `alpha` goes from 0 (invisible) to 1 (solid, the default).

Result (`iris_histogram_species.png`):

![Histogram of petal length, colored by species](images/iris_histogram_species.png)

**In Excel:** this is like making three histograms (one per filtered species) and stacking them on top of each other with the fill transparency set to 50%. Excel makes this awkward. In Python it is three lines.

**What you see:**
- The **left peak** from section 4 is entirely **setosa** (blue).
- The **right peak** is **versicolor** (orange) and **virginica** (green) next to each other.
- Between about 4.5 and 5.2 cm the orange and green bars overlap. The mixed olive color shows flowers of both species with the same petal length. Petal length alone cannot tell those flowers apart.

The plain histogram showed *that* there are hidden groups. Adding the species colors shows *which* groups they are.

---

## 8. Box Plot — Petal Length per Species

Question: *"How do the petal lengths of the three species compare?"*

### First try: one average per species

We already have the three filtered sheets from section 6. Select the petal length column of each and take the average:

```python
setosa_avg     = setosa['petal_length'].mean()
versicolor_avg = versicolor['petal_length'].mean()
virginica_avg  = virginica['petal_length'].mean()

print("setosa:", setosa_avg)
print("versicolor:", versicolor_avg)
print("virginica:", virginica_avg)
```

Output:
```
setosa: 1.4620000000000002
versicolor: 4.26
virginica: 5.5520000000000005
```

(The `...0002` at the end is normal floating-point rounding. Use `round(setosa_avg, 2)` if you want `1.46`.)

**In Excel:** filter the sheet to *setosa*, then type `=AVERAGE(C:C)` (or in one step without filtering: `=AVERAGEIF(E:E, "setosa", C:C)`). Repeat for the other two species.

> **Shortcut: `groupby`**
>
> "Filter each category, then average a column" is so common that Pandas has a one-line shortcut for it:
>
> ```python
> averages = df.groupby('species')['petal_length'].mean()
> print(averages)
> ```
>
> Output:
> ```
> species
> setosa        1.462
> versicolor    4.260
> virginica     5.552
> Name: petal_length, dtype: float64
> ```
>
> Read it in three steps:
> 1. `df.groupby('species')` **splits** the rows into groups by species, as if you made the three filtered sheets yourself.
> 2. `['petal_length']` selects the petal length column in every group.
> 3. `.mean()` **averages** each group and **combines** the results into one small table.
>
> These are the same numbers we computed by hand above. **In Excel:** this is a *Pivot Table* with Rows = species and Values = Average of petal_length.
>
> `groupby` is one of the most-used Pandas operations in real data work. Use it once you understand what it does for you: the filter-then-average steps above.

### Why one number is not enough

An average squeezes 50 flowers into one number. It does not tell you whether all setosa petals are about 1.5 cm, or whether some are 0.5 cm and others 2.5 cm. It also cannot tell you whether the longest versicolor petals are longer than the shortest virginica petals. To compare groups properly, we want to see the **spread** of each group, not only its middle.

A bar plot of the three averages would hide all of that. Bar plots are for values that really are one number per category, like sales per console. For many measurements per category, use a **box plot**.

### The box plot

A box plot summarizes all the values of a group in one picture. We give `plt.boxplot` a list with one column per group:

```python
plt.boxplot([setosa['petal_length'],
             versicolor['petal_length'],
             virginica['petal_length']])
plt.xticks([1, 2, 3], ['setosa', 'versicolor', 'virginica'])   # name the boxes
plt.title('Petal Length by Species')
plt.xlabel('Species')
plt.ylabel('Petal length (cm)')
plt.savefig('iris_boxplot.png')
plt.clf()
```

Matplotlib numbers the boxes 1, 2, 3 from left to right. `plt.xticks([1, 2, 3], [...])` replaces those numbers with the species names.

Result (`iris_boxplot.png`):

![Box plot of petal length per species](images/iris_boxplot.png)

**How to read a box plot:**
- The **orange line** inside the box is the **median**: half of the flowers are below it, half above.
- The **box** holds the middle 50% of the flowers. The bottom edge is the 25% mark, the top edge is the 75% mark. A tall box means the values are spread out; a short box means they are close together.
- The **whiskers** (the lines above and below the box) reach the smallest and largest values that are still "normal".
- The **circles** are **outliers**: single flowers that are unusually far from the rest of their group.

**In Excel:** select the data and choose *Insert → Statistic Chart → Box and Whisker* (Excel 2016 and newer).

**What you see:**
- Setosa has a tiny box around 1.5 cm. All setosa petals are short and almost the same length, with a few outliers at 1.0, 1.1 and 1.9 cm.
- Versicolor (about 3–5 cm) and virginica (about 4.5–7 cm) are much longer and more spread out.
- Setosa's box is far below the others with a big gap. That gap is the empty space between 2 and 3 cm in the histogram.
- The top whisker of versicolor (5.1 cm) is higher than the bottom whisker of virginica (4.5 cm). Their ranges overlap, which is why their dots overlap in the scatter plot. Three averages in a bar plot would never have shown you this.

---

## 9. Pandas vs Excel — Summary

| What we did | Pandas / Matplotlib | Excel |
|---|---|---|
| Open the file | `df = pd.read_csv('iris.csv')` | File → Open |
| Look at the first rows | `df.head()` | Scroll to the top |
| Select a column | `df['petal_length']` | Click column header C |
| Keep only one species | `df[df['species'] == 'setosa']` | AutoFilter on column E |
| Average of a column | `setosa['petal_length'].mean()` | `=AVERAGE(C:C)` / `=AVERAGEIF(...)` |
| Average per category (shortcut) | `df.groupby('species')['petal_length'].mean()` | Pivot Table |
| Histogram | `plt.hist(column, bins=20)` | Insert → Histogram |
| Same bins, see-through bars | `plt.hist(..., range=(1, 7), alpha=0.5)` | Axis bin options, fill transparency |
| Scatter | `plt.scatter(col_x, col_y)` | Insert → Scatter |
| Box plot | `plt.boxplot([col1, col2, col3])` | Insert → Box and Whisker |
| Save the chart | `plt.savefig('file.png')` | Right-click chart → Save as Picture |

| Plot | Data | Question it answers |
|------|------|---------------------|
| Histogram | `petal_length` | What petal lengths occur, and how often? (two peaks → hidden groups) |
| Histogram by species | `petal_length` per species | Which species make up each peak? |
| Scatter | `petal_length` vs `petal_width` | How do two measurements of the same flower relate? |
| Box plot | `petal_length` per species | How do the groups compare, including their spread? |

---
*© 2026 Levent Albayrak. Distributed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).*
