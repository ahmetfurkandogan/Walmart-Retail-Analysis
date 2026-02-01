import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns

# to read data
df = pd.read_csv('Walmart_Store_sales.csv')


df['Date'] = pd.to_datetime(df['Date'], dayfirst= True) # Converting Data column to datetime format
df['Year'] = df['Date'].dt.year # From date column extract the year information
df['Month'] = df['Date'].dt.month # from date column extract the year information 
df['Quarter'] = df['Date'].dt.quarter # from date column extract the quarter information about (quarter 1 to 4 )
df['Semester'] = df['Month'].apply(lambda x: 1 if x <= 6 else 2) # apply the function and if month less and equal than 6 it means semester 1 else semester 2 
print(df.head()) # to get information about first 5 row

# Maximum Sales
sum_sales = df.groupby('Store')['Weekly_Sales'].sum() # to sum up sales
total_sales = sum_sales.idxmax() # to find max sales
print('Maximum sales: ', total_sales) 


# Standard Deviation and Coefficient 
standard_dev = df.groupby('Store')['Weekly_Sales'].agg(['std','mean']) # Calculate the standard deviation (std) and mean for each store
standard_dev['Coefficient'] = standard_dev['std'] / standard_dev['mean'] # Calculate the coefficient; formula = (standard deviation / mean)
total_standard_deviation = standard_dev['std'].idxmax() # find the maximum standard deviation
print('Highest standard deviation for store: ', total_standard_deviation)
print(standard_dev.head()) 

# Calculation the growth (comparison Q2 and Q3)
year_2012 = df[df['Year'] == 2012] # To get information about 2012
quarter3 = year_2012[year_2012['Quarter'] == 3].groupby('Store')['Weekly_Sales'].sum() # To sum up sales from Quarter 3. If we add 'CONDITIONS' we we have to write like this.
quarter2 = year_2012[year_2012['Quarter'] == 2].groupby('Store')['Weekly_Sales'].sum() # To sum up sales from Quarter 2 
growth = ((quarter3 - quarter2) / quarter2) * 100 # Calculation difference between Quarter 2 and Quarter 3 sales (growth)

print('Growth %: ', growth.sort_values(ascending= False)) 


non_holiday_mean = df[df['Holiday_Flag'] == 0]['Weekly_Sales'].mean() # Calculate the mean value for non-holiday 
holiday_mean = df[df['Holiday_Flag'] == 1]['Weekly_Sales'].mean() # calculate the mean value for holiday 

# Compare the holiday and non holiday mean
if holiday_mean > non_holiday_mean: 
    print('Holiday sales are high')
else:
    print('Holiday sales are low')

monthly_sales = df.groupby(['Year','Month'])['Weekly_Sales'].sum() # To sum up year and month sales
semester_sales = df.groupby(['Year','Semester'])['Weekly_Sales'].sum() # To sum up year and semester sales 

print('Monthly Sales: ', monthly_sales)
print('Semester Sales: ',semester_sales)


# Histogram Graph for Weekly Sales Distribution
plt.figure(num='Weekly Sales',figsize=(10,6))
plt.hist(df['Weekly_Sales'], bins=40)  # Draw histogram of Weekly_Sales
plt.title('Distribution of Weekly Sales') 
plt.xlabel('Weekly Sales')
plt.ylabel('Frequency')
plt.tight_layout()


# Line Plot Graph for Monthly Sales Trend
plt.figure(num='Time Trend',figsize=(12,6))
monthly_sales.plot() # Draw monthly total sales as a line chart
plt.title('Monthly Sales Trend')
plt.xlabel('Year - Month')
plt.ylabel('Total Weekly Sales')
plt.tight_layout()


# Box Plot Graph for Comprasion to Holiday vs Non-Holiday
plt.figure(num='Holiday Comparision',figsize=(8,6))
sns.boxplot(x='Holiday_Flag', y='Weekly_Sales', data=df)
plt.title('Holiday vs Non-Holiday Weekly Sales')
plt.xlabel('Holiday Flag (0 = No, 1 = Yes)')
plt.ylabel('Weekly Sales')
plt.tight_layout()

# Show all graphs
plt.show() 
