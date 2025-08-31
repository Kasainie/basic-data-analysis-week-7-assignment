import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# To make plots look nicer
sns.set_style('whitegrid')

# Let's use a sample sales dataset for this example.
# We'll create a dummy DataFrame to simulate the data loading process.
data = {
    'Date': pd.to_datetime(['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05',
                          '2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05']),
    'Region': ['North', 'South', 'North', 'South', 'North', 'South', 'North', 'South', 'North', 'South'],
    'Product': ['A', 'B', 'A', 'C', 'B', 'A', 'B', 'A', 'C', 'B'],
    'Sales': [150, 200, 160, 220, 180, 170, 210, 190, 230, 200],
    'Profit': [50, 75, 55, 80, 60, 65, 80, 70, 85, 75]
}
df = pd.DataFrame(data)

# Save the DataFrame to a CSV file to simulate reading from a file
df.to_csv('sales_data.csv', index=False)

# --- Task 1: Load and Explore the Dataset ---
print("Task 1: Load and Explore the Dataset\n")

# Load the dataset
try:
    df = pd.read_csv('sales_data.csv')
    print("Dataset loaded successfully.\n")
except FileNotFoundError:
    print("Error: The file 'sales_data.csv' was not found.")
    exit()

# Display the first few rows
print("First 5 rows of the dataset:")
print(df.head())
print("\n" + "="*50 + "\n")

# Check data types and missing values
print("Dataset Info:")
df.info()
print("\n" + "="*50 + "\n")

# In this example, there are no missing values, but if there were,
# we would handle them here. For instance, to fill with the mean:
# df.fillna(df.mean(), inplace=True)
# Or to drop rows with missing values:
# df.dropna(inplace=True)

# Convert 'Date' column to datetime objects
df['Date'] = pd.to_datetime(df['Date'])
print("Converted 'Date' column to datetime objects.\n")

# --- Task 2: Basic Data Analysis ---
print("Task 2: Basic Data Analysis\n")

# Compute basic statistics of numerical columns
print("Basic statistics of the numerical columns:")
print(df.describe())
print("\n" + "="*50 + "\n")

# Group by 'Region' and calculate the mean of 'Sales'
print("Average Sales per Region:")
sales_by_region = df.groupby('Region')['Sales'].mean()
print(sales_by_region)
print("\n" + "="*50 + "\n")

# Group by 'Product' and calculate the mean of 'Profit'
print("Average Profit per Product:")
profit_by_product = df.groupby('Product')['Profit'].mean()
print(profit_by_product)
print("\n" + "="*50 + "\n")

# Findings:
# - The dataset contains information about sales and profits across different regions and products over a few days.
# - The average sales in the North and South regions are quite similar.
# - Product C seems to have a higher average profit compared to products A and B.

# --- Task 3: Data Visualization ---
print("Task 3: Data Visualization\n")

# 1. Line chart showing sales trend over time
plt.figure(figsize=(10, 6))
df.groupby('Date')['Sales'].sum().plot(kind='line', marker='o', color='purple')
plt.title('Daily Total Sales Trend', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Total Sales', fontsize=12)
plt.grid(True)
plt.show()
print("Line chart created successfully.\n")

# 2. Bar chart showing average sales per region
plt.figure(figsize=(8, 6))
sales_by_region.plot(kind='bar', color=['skyblue', 'salmon'])
plt.title('Average Sales by Region', fontsize=16)
plt.xlabel('Region', fontsize=12)
plt.ylabel('Average Sales', fontsize=12)
plt.xticks(rotation=0)
plt.show()
print("Bar chart created successfully.\n")

# 3. Histogram of Sales to understand its distribution
plt.figure(figsize=(8, 6))
sns.histplot(df['Sales'], kde=True, bins=5, color='green')
plt.title('Distribution of Sales', fontsize=16)
plt.xlabel('Sales', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.show()
print("Histogram created successfully.\n")

# 4. Scatter plot of Sales vs. Profit
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Sales', y='Profit', data=df, hue='Region', style='Product', s=100)
plt.title('Sales vs. Profit', fontsize=16)
plt.xlabel('Sales', fontsize=12)
plt.ylabel('Profit', fontsize=12)
plt.legend(title='Category', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.show()
print("Scatter plot created successfully.\n")

print("All visualizations created and displayed.")
