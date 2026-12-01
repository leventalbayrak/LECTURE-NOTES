import pandas as pd
import matplotlib.pyplot as plt

# Run this script from the folder that contains flights.csv:
#   cd lecture14/code
#   python flights_plots.py
#
# Data source (download once, save next to this script):
#   https://raw.githubusercontent.com/mwaskom/seaborn-data/master/flights.csv

# Load the sheet: monthly airline passengers (thousands), 1949-1960
df = pd.read_csv('flights.csv')
print(df.head())

# ---------------------------------------------------------------
# 1. Line plot: passengers month by month during ONE year (1960)
# ---------------------------------------------------------------
year_1960 = df[df['year'] == 1960]          # filter rows
print(year_1960)

plt.plot(year_1960['month'], year_1960['passengers'], marker='o')
plt.title('Airline Passengers in 1960')
plt.xlabel('Month')
plt.ylabel('Passengers (thousands)')
plt.xticks(rotation=45)                     # tilt month names so they fit
plt.tight_layout()                          # keep labels inside the image
plt.savefig('flights_1960_line.png')
plt.clf()

# ---------------------------------------------------------------
# 2. Line plot: total passengers per year, 1949-1960
# ---------------------------------------------------------------
years = []
totals = []

for year in range(1949, 1961):
    rows_of_year = df[df['year'] == year]           # filter one year
    total = rows_of_year['passengers'].sum()        # add up its 12 months
    years.append(year)
    totals.append(total)
    print(year, total)

plt.plot(years, totals, marker='o')
plt.title('Airline Passengers per Year')
plt.xlabel('Year')
plt.ylabel('Passengers (thousands)')
plt.savefig('flights_yearly_line.png')
plt.clf()

# Shortcut: groupby does the whole loop above in one line
# (Excel: Pivot Table, Rows = year, Values = Sum of passengers)
yearly = df.groupby('year')['passengers'].sum()
print(yearly)

print("Saved: flights_1960_line.png, flights_yearly_line.png")
