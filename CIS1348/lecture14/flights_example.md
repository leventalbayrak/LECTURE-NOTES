
---
*© 2026 Levent Albayrak. Distributed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).*

# Real Data Example — Airline Passengers


## Table of Contents
1. [The Airline Passengers Data Set](#1-the-airline-passengers-data-set)
2. [Getting the Data](#2-getting-the-data)
3. [Loading the Sheet](#3-loading-the-sheet)
4. [Line Plot — One Year, Month by Month](#4-line-plot--one-year-month-by-month)
5. [Line Plot — Total Passengers per Year](#5-line-plot--total-passengers-per-year)
6. [Bar Plot — Average Passengers per Month](#6-bar-plot--average-passengers-per-month)
7. [Pandas vs Excel — Summary](#7-pandas-vs-excel--summary)

---

## 1. The Airline Passengers Data Set

A line plot needs **one value that changes over time**. The Iris data (`iris_example.md`) has no time column: 150 flowers were measured once, not followed over time. Drawing a line through them would connect flowers that have nothing to do with each other.

So for line plots we use a different real data set: the number of airline passengers (in thousands) for every month from January 1949 to December 1960. That is 12 years × 12 months = 144 rows.

The full runnable script is `code/flights_plots.py`.

---

## 2. Getting the Data

Download the file once and save it as `flights.csv` in the same folder as your script:

https://raw.githubusercontent.com/mwaskom/seaborn-data/master/flights.csv

(A copy is already in `code/flights.csv`.) The first lines look like this:

```
year,month,passengers
1949,January,112
1949,February,118
1949,March,132
```

---

## 3. Loading the Sheet

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('flights.csv')
print(df.head())
```

Output:
```
   year     month  passengers
0  1949   January         112
1  1949  February         118
2  1949     March         132
3  1949     April         129
4  1949       May         121
```

**In Excel:** *File → Open → flights.csv*. You get a sheet with three columns: A = year, B = month, C = passengers.

> As with Iris: run the script from the folder that holds `flights.csv`, and call `plt.clf()` after each `plt.savefig(...)`.

---

## 4. Line Plot — One Year, Month by Month

Question: *"How did the number of passengers change during 1960?"* One value (passengers) over time (months), so we use a **line plot**.

First keep only the 1960 rows:

```python
year_1960 = df[df['year'] == 1960]
print(year_1960)
```

Output:
```
     year      month  passengers
132  1960    January         417
133  1960   February         391
134  1960      March         419
135  1960      April         461
136  1960        May         472
137  1960       June         535
138  1960       July         622
139  1960     August         606
140  1960  September         508
141  1960    October         461
142  1960   November         390
143  1960   December         432
```

**In Excel:** AutoFilter on column A, tick only *1960*. You see 12 rows. Notice that the row numbers on the left (132–143) are kept from the original sheet, just as Excel keeps the original row numbers of filtered rows.

Now plot the month column against the passengers column:

```python
plt.plot(year_1960['month'], year_1960['passengers'], marker='o')
plt.title('Airline Passengers in 1960')
plt.xlabel('Month')
plt.ylabel('Passengers (thousands)')
plt.xticks(rotation=45)     # tilt the month names so they don't overlap
plt.tight_layout()          # make sure the tilted names fit in the image
plt.savefig('flights_1960_line.png')
plt.clf()
```

Result (`flights_1960_line.png`):

![Line plot of airline passengers per month in 1960](images/flights_1960_line.png)

`marker='o'` draws a dot on each month, so you can see the actual measurements and not only the line between them.

**In Excel:** select columns B and C of the filtered rows, then *Insert → Line Chart*.

**What you see:** passengers rise through spring, peak in July and August (summer holidays), and drop in autumn, with the lowest point in November. A pattern that repeats every year like this is called **seasonality**. It is hard to see in a column of 12 numbers and obvious in the plot.

---

## 5. Line Plot — Total Passengers per Year

Question: *"Did air travel grow from 1949 to 1960?"* For this we want one number per year: the total of its 12 months.

**In Excel** you would filter to 1949, select column C and look at the *Sum* in the status bar (or type `=SUM(C2:C13)`), write it down, then do the same for 1950, 1951, and so on. Or in one formula per year: `=SUMIF(A:A, 1949, C:C)`.

In Python we do exactly the same thing, with a loop doing the repetition for us:

```python
years = []
totals = []

for year in range(1949, 1961):
    rows_of_year = df[df['year'] == year]          # filter: only this year
    total = rows_of_year['passengers'].sum()       # sum its passengers column
    years.append(year)
    totals.append(total)
    print(year, total)
```

Output:
```
1949 1520
1950 1676
1951 2042
1952 2364
1953 2700
1954 2867
1955 3408
1956 3939
1957 4421
1958 4572
1959 5140
1960 5714
```

`range(1949, 1961)` gives 1949, 1950, ... 1960 (the end number is not included). Each pass through the loop is one "filter, sum, write it down" step. At the end, `years` and `totals` are two plain lists, the same small table you would build by hand in Excel.

Plot them:

```python
plt.plot(years, totals, marker='o')
plt.title('Airline Passengers per Year')
plt.xlabel('Year')
plt.ylabel('Passengers (thousands)')
plt.savefig('flights_yearly_line.png')
plt.clf()
```

Result (`flights_yearly_line.png`):

![Line plot of total airline passengers per year, 1949-1960](images/flights_yearly_line.png)

**What you see:** the line climbs every single year. Air travel almost quadrupled in 12 years, from about 1.5 million to 5.7 million passengers.

> **Shortcut: `groupby`**
>
> The loop above does "for every year: filter, then sum". This is so common that Pandas has a one-line shortcut for it:
>
> ```python
> yearly = df.groupby('year')['passengers'].sum()
> print(yearly)
> ```
>
> Output:
> ```
> year
> 1949    1520
> 1950    1676
> 1951    2042
> ...
> 1959    5140
> 1960    5714
> Name: passengers, dtype: int64
> ```
>
> Read it in three steps:
> 1. `df.groupby('year')` **splits** the rows into one group per year, the same filtering the loop does.
> 2. `['passengers']` selects the passengers column in every group.
> 3. `.sum()` **adds up** each group and **combines** the results into one small table.
>
> These are the same totals the loop produced. **In Excel:** this is a *Pivot Table* with Rows = year and Values = Sum of passengers.
>
> The result is a Series: `yearly.index` holds the years and `yearly.values` holds the totals, so it replaces both lists:
>
> ```python
> plt.plot(yearly.index, yearly.values, marker='o')
> ```
>
> `groupby` is one of the most-used Pandas operations in real data work. Use it once you understand what it does for you: the loop from this section.

---

## 6. Bar Plot — Average Passengers per Month

Question: *"Which month is the busiest, on average over all 12 years?"* We want **one number per category**, where the category is the month. That is a **bar plot**.

This is different from the line plot in section 4. There we followed **one year** through time. Here every bar is a summary of the same month across all 12 years (all Januaries, all Februaries, ...), and we compare those summaries side by side.

**In Excel** you would filter column B to *January*, type `=AVERAGE(C:C)`, write the number down, and repeat for every month. Or in one formula per month: `=AVERAGEIF(B:B, "January", C:C)`.

In Python, the same thing with a loop:

```python
months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']
month_averages = []

for month in months:
    rows_of_month = df[df['month'] == month]          # filter: this month, all 12 years
    average = rows_of_month['passengers'].mean()      # average its passengers column
    month_averages.append(average)
    print(month, round(average, 1))
```

Output:
```
January 241.8
February 235.0
March 270.2
April 267.1
May 271.8
June 311.7
July 351.3
August 351.1
September 302.4
October 266.6
November 232.8
December 261.8
```

We write the month names out by hand so the bars appear in calendar order. `months` and `month_averages` are now the small two-column table you would build in Excel. Plot it:

```python
plt.bar(months, month_averages)
plt.title('Average Passengers per Month (1949-1960)')
plt.xlabel('Month')
plt.ylabel('Average passengers (thousands)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('flights_month_bar.png')
plt.clf()
```

Result (`flights_month_bar.png`):

![Bar plot of average passengers per month](images/flights_month_bar.png)

**In Excel:** select the small 12-row table and choose *Insert → Column Chart*.

**What you see:** July and August are the busiest months (about 350 thousand passengers on average), and November and February are the quietest (about 235 thousand). This is the seasonality from section 4, but now it is averaged over 12 years instead of shown for one year.

> **`groupby` gotcha:** `df.groupby('month')['passengers'].mean()` gives the same 12 averages, but **sorted alphabetically** (April, August, December, ...). Pandas does not know that month names have a calendar order. That is one more reason to understand the loop version: there you decide the order yourself.

---

## 7. Pandas vs Excel — Summary

| What we did | Pandas / Matplotlib | Excel |
|---|---|---|
| Open the file | `df = pd.read_csv('flights.csv')` | File → Open |
| Keep only one year | `df[df['year'] == 1960]` | AutoFilter on column A |
| Select a column | `year_1960['passengers']` | Click column header C |
| Total of a column | `rows_of_year['passengers'].sum()` | `=SUM(C2:C13)` / `=SUMIF(...)` |
| Repeat for every year | `for year in range(1949, 1961):` | Copy the formula down 12 rows |
| Total per year (shortcut) | `df.groupby('year')['passengers'].sum()` | Pivot Table |
| Average of a column | `rows_of_month['passengers'].mean()` | `=AVERAGEIF(B:B, "January", C:C)` |
| Line chart | `plt.plot(x, y, marker='o')` | Insert → Line Chart |
| Bar chart | `plt.bar(names, values)` | Insert → Column Chart |

| Plot | Data | Question it answers |
|------|------|---------------------|
| Line (1960) | `passengers` per `month` | How does traffic change within a year? (seasonality) |
| Line (yearly) | total `passengers` per `year` | How does traffic change over the years? (growth) |
| Bar | average `passengers` per `month` | Which month is busiest? (one number per category) |

---
*© 2026 Levent Albayrak. Distributed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).*
