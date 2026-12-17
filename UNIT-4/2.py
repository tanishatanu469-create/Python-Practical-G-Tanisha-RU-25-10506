'''Simulate a 30-day dataset of 4 stores/cities by creating a 1D NumPy array of 120 random values and reshaping
it into a (30, 4) matrix (plus a (3, 10, 4) weekly view). Compute row-wise/column-wise statistics (sum, 
mean, std, argmax), extract specific week/store slices, use boolean indexing to isolate outliers above the 
90th percentile, apply broadcasting to normalize/convert values (e.g., percentage share or tax), and 
replace invalid values with masked medians'''


import numpy as np

# 1. Create a 1D NumPy array of 120 random sales values
np.random.seed(10)

sales_1d = np.random.randint(1000, 10000, 120)

print("1D SALES ARRAY:")
print(sales_1d)

# 2. Reshape into a 30 x 4 matrix
sales = sales_1d.reshape(30, 4)

print("\n2D SALES MATRIX (30 DAYS x 4 STORES):")
print(sales)
print("Shape:", sales.shape)

# 3. Create a 3D weekly view (3 weeks x 10 days x 4 stores)
weekly_sales = sales.reshape(3, 10, 4)

print("\n3D WEEKLY VIEW:")
print(weekly_sales)
print("Shape:", weekly_sales.shape)

# 4. Calculate row-wise statistics (day-wise)
print("\nROW-WISE STATISTICS:")

print("Daily Sum:")
print(np.sum(sales, axis=1))

print("Daily Mean:")
print(np.mean(sales, axis=1))

print("Daily Standard Deviation:")
print(np.std(sales, axis=1))

print("Highest Sales Store Index Each Day:")
print(np.argmax(sales, axis=1))

# 5. Calculate column-wise statistics (store-wise)
print("\nCOLUMN-WISE STATISTICS:")

print("Total Sales of Each Store:")
print(np.sum(sales, axis=0))

print("Average Sales of Each Store:")
print(np.mean(sales, axis=0))

print("Standard Deviation of Each Store:")
print(np.std(sales, axis=0))

print("Day Index of Maximum Sales for Each Store:")
print(np.argmax(sales, axis=0))

# 6. Extract specific week and store slices

print("\nSLICING OPERATIONS:")

# First week sales
print("Week 1 Sales:")
print(weekly_sales[0, :, :])

# Second week sales
print("Week 2 Sales:")
print(weekly_sales[1, :, :])

# Sales of Store C for all 30 days
print("Store C Sales:")
print(sales[:, 2])

# Store A sales during Week 3
print("Store A Sales in Week 3:")
print(weekly_sales[2, :, 0])

# 7. Boolean indexing to find outliers above 90th percentile

percentile_90 = np.percentile(sales, 90)

outliers = sales[sales > percentile_90]

print("\nOUTLIER ANALYSIS:")
print("90th Percentile:", percentile_90)
print("Sales Above 90th Percentile:")
print(outliers)

# 8. Broadcasting: Calculate percentage share of each store
# Each day's total is used as the denominator

daily_total = np.sum(sales, axis=1, keepdims=True)

percentage_share = (sales / daily_total) * 100

print("\nPERCENTAGE SHARE OF EACH STORE:")
print(np.round(percentage_share, 2))

# Broadcasting: Add 18% tax to every sales value

sales_with_tax = sales * 1.18

print("\nSALES AFTER ADDING 18% TAX:")
print(np.round(sales_with_tax, 2))

# 9. Introduce invalid values for demonstration
sales_invalid = sales.astype(float)

sales_invalid[2, 1] = np.nan
sales_invalid[5, 2] = -1
sales_invalid[12, 0] = np.nan
sales_invalid[20, 3] = -1

print("\nDATA WITH INVALID VALUES:")
print(sales_invalid)

# 10. Mask invalid values (NaN and negative values)

masked_sales = np.ma.masked_invalid(sales_invalid)
masked_sales = np.ma.masked_less(masked_sales, 0)

print("\nMASKED SALES DATA:")
print(masked_sales)

# 11. Calculate median for each store ignoring invalid values

store_medians = np.ma.median(masked_sales, axis=0)

print("\nMEDIAN SALES OF EACH STORE:")
print(store_medians)

# 12. Replace invalid values with corresponding store medians

clean_sales = masked_sales.filled(0)

for i in range(4):
    clean_sales[:, i] = np.where(
        masked_sales.mask[:, i],
        store_medians[i],
        clean_sales[:, i]
    )

print("\nCLEANED SALES DATA:")
print(clean_sales)

print("\nFINAL DATA SHAPE:")
print(clean_sales.shape)

print("\nSales analysis completed successfully!")
