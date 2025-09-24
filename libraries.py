import pandas as pd
import matplotlib.pyplot as plt 

# Loading the file
df = pd.read_csv("sales.csv")

# Showing the first rows
print(df.head())


# Removing duplicates
df.drop_duplicates()

# Handling datatype
df['Total Profit'] = df['Total Profit'].astype(int)

# aggregate based on country's revenue
grouping = df.groupby('Country').agg({'Total Revenue': 'count'})
print(grouping)

# Statistical operation
compute_stats = df['Total Profit'].describe()
print(compute_stats)




# Simple Line Plot
plt.plot(df['Region'],df['Total Profit'])
plt.xlabel('Total Profit')
plt.ylabel('Region')
plt.title('Total Profit Of Each Region')
plt.show()


# Bar Plot
df.groupby('Region')['Total Cost'].mean().plot(kind = 'bar')
plt.xlabel('Region')
plt.ylabel('Average Cost')
plt.title('Average Cost by Region')
plt.show()


# Histogram
df['Units Sold'].plot(kind = 'hist', bins = 10)
plt.xlabel('unit_item')
plt.title('Unit Of Item Sold')
plt.show()


# Scatter
df.plot(kind = 'scatter', x = 'Region', y = 'Sales Channel')
plt.title('Region Vs Sale Channel')
plt.show()

