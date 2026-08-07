import pandas as pd
import numpy as np

# Load dataset

Customers = pd.read_csv("Capstone Customers.csv")
Orders = pd.read_csv("Capstone Orders.csv")


# Check column names
print("Customers Columns:")
print(Customers.columns)
print("\nOrders Columns:")
print(Orders.columns)



def clean_column_names(df):
    """
    Removes extra spaces from column names.
    """
    df.columns = df.columns.str.strip()
    return df
customers = clean_column_names(Customers)
orders = clean_column_names(Orders)


# Clean Region values
if "Region" in customers.columns:
    customers["Region"] = customers["Region"].str.strip().str.title()


# Verify cleaned Region values
print("\nUnique Regions:")
print(customers["Region"].unique())

# Replace missing Region values
customers["Region"] = customers["Region"].fillna("Unknown")


# Validate Dataset


def validate_data(df, name):
    print(f"\n{name} Dataset Validation")
    print("-" * 40)
    print("Shape:", df.shape)
    print("Missing Values:")
    print(df.isnull().sum())
    print("Duplicate Rows:", df.duplicated().sum())

## Validate Customers dataset
validate_data(customers, "Customers")

## Validate Orders dataset
validate_data(orders, "Orders")

#6.Display First Five Rows
print(customers.head())
print(orders.head())

#7.Display Dataset Shape - total rows and columns
print(customers.shape)
print(orders.shape)

#8.Display Dataset Information - Data types, non-null values,memory usage
customers.info()
orders.info()

# Merge datasets
print("\nMerging Datasets")
merged = pd.merge(customers, orders,
    on="CustomerID",
    how="inner"
)
print("\nMerged Dataset")

# Verify cleaned Region values
print("\nUnique Regions:")
print(merged["Region"].unique())


sales = merged["Sales"]

print("Dataset Loaded Successfully")

#Verify with Pandas

# Mean

print("\nMean")

mean_sales = sales.mean()

print(mean_sales)

# Median

print("\nMedian")

median_sales = sales.median()

print(median_sales)

# Mode

print("\nMode")

mode_sales = sales.mode()

print(mode_sales)

# Standard Deviation


print("\nStandard Deviation")

std_sales = sales.std()

print(std_sales)

# Variance

print("\nVariance")

variance_sales = sales.var()

print(variance_sales)

#6. Minimum and Maximum

#Minimum

print("\nMinimum Sales")

print(sales.min())

#Maximum

print("\nMaximum Sales")

print(sales.max())

#7. Range

#Formula

#Range = Maximum − Minimum

range_sales = sales.max() - sales.min()

print("\nRange")

print(range_sales)

#8. Percentiles

#Percentiles divide the ordered data into positions.

#25th Percentile (Q1)

print("\n25th Percentile")

print(sales.quantile(0.25))

#50th Percentile (Median)
print("\n50th Percentile")

print(sales.quantile(0.50))

#75th Percentile (Q3)
print("\n75th Percentile")

print(sales.quantile(0.75))

#Part B — Interpretation
#1. Compute descriptive statistics for Sales, Profit, Quantity and Discount
columns = ["Sales", "Profit", "Quantity", "Discount"]

print(merged[columns].describe())

#2. Generate a correlation matrix
correlation_matrix = merged[["Sales", "Profit", "Quantity", "Discount"]].corr()

print("\nCorrelation Matrix")
print(correlation_matrix)

#4. Highest relative variability
#Compare standard deviation to mean.
columns = ["Sales", "Profit", "Quantity", "Discount"]

for col in columns:
    mean = merged[col].mean()
    std = merged[col].std()
    cv = std / mean

    print(f"{col}")
    print(f"Mean = {mean:.2f}")
    print(f"Std = {std:.2f}")
    print(f"CV = {cv:.2f}\n")

# 5. Mean Profit by Region

#Calculate using:
mean_profit_region = merged.groupby("Region")["Profit"].mean()

print("\nMean Profit by Region")
print(mean_profit_region)


 #mean higher or lower than the median, and what does that tell you about the shape of the data?
# Mean > Median
# Interpretation:
# The mean Sales is higher than the median Sales.
# This indicates that the Sales distribution is positively (right) skewed.
# A few very large sales values pull the average upward,
# while most orders have lower Sales values.
#A small number of very large orders increase the average more than the median.


#2.Statistic	Interpretation
#Sales :The average sale is 219.44, while the median is 102.47. Since the mean is much higher than the median, a few very large orders are increasing the average. Sales are positively skewed.
#Profit :The average profit is 203.96, but profits range from -2428.77 (large loss) to 3046.00 (large gain). This shows the business has both highly profitable and highly unprofitable orders.
#Quantity :	Customers typically purchase around 4 items per order. The negative minimum value (-6) suggests returns or data corrections.
#Discount	:The average discount is 7.57%. Most orders receive small discounts, with the maximum discount being 30%.

#3. Interpretation of every correlation above 0.3 or below -0.3

#Sales and Profit (0.606388) Sales and Profit have a strong positive correlation (0.606388). This means larger sales usually generate higher profits.
 #suggests that increasing sales is generally associated with increased profitability.

#4. Interpretation of Highest relative variability (compare std to mean)

#Profit has the highest relative variability (CV ≈ 2.14).
#Profit varies much more than the other variables relative to its average value.
#Some orders generate very high profits while others result in significant losses.

# 5. Mean Profit by Region
#The mean profit differs across regions,suggesting that the differences appear meaningful rather than just random noise.
#The difference between the highest (East) and lowest (Central) mean profit is substantial, indicating that profitability may vary by region.
#The East region has the highest average profit (312.24), followed by South (258.66) and North (190.18), while Central (143.55) and Unknown (146.40) have the lowest average profits.


#Part C — Correlation vs causation

#The correlation between Profit and Discount (r = -0.120874) is a weak negative correlation, suggesting that as discounts increase, profits tend to decrease slightly. 
#However, this does not mean that discounts directly cause lower profits, because factors such as sales volume, product category, customer demand, and product costs may also influence profit. 
#To establish a causal relationship, additional data on product costs, pricing, discount policies, and sales volume, or a controlled experiment comparing different discount levels, would be needed.
