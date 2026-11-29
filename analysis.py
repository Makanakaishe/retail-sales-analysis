import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Set up the file paths
input_file = 'data.csv'
clean_file = 'cleaned_data.xlsx'

print("Loading data...")
# Load the data (using encoding for this specific dataset)
df = pd.read_csv(input_file, encoding='unicode_escape')

print(f"Original rows: {len(df)}")

# 2. CLEANING DATA
# Remove missing Customer IDs
df = df.dropna(subset=['CustomerID'])

# Remove returns (negative quantities)
df = df[df['Quantity'] > 0]

# Remove zero/negative prices
df = df[df['UnitPrice'] > 0]

# 3. CALCULATE REVENUE
df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']

# 4. FIX DATES
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

print(f"Cleaned rows: {len(df)}")

# 5. SAVE THE CLEAN DATA
# We save this so you have a clean Excel file to upload to GitHub later!
print("Saving cleaned data to Excel...")
df.to_excel(clean_file, index=False)
print(f"Cleaned data saved as {clean_file}")

# -----------------------------------------
# 6. CREATE THE CHARTS FOR YOUR DASHBOARD
# -----------------------------------------
print("Generating charts...")

# Set a professional visual style
sns.set_theme(style="whitegrid")

# --- CHART 1: Revenue Trends Over Time ---
# Group by month
monthly_revenue = df.set_index('InvoiceDate').resample('M')['TotalRevenue'].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly_revenue, x='InvoiceDate', y='TotalRevenue', color='royalblue', linewidth=2.5)
plt.title('Total Revenue Trend Over Time', fontsize=16, fontweight='bold')
plt.xlabel('Date', fontsize=12)
plt.ylabel('Total Revenue ($)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart1_revenue_trend.png', dpi=300) # Saves the chart as an image
plt.close()

# --- CHART 2: Top 10 Selling Products ---
top_products = df.groupby('Description')['TotalRevenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_products.values, y=top_products.index, palette='viridis')
plt.title('Top 10 Products by Revenue', fontsize=16, fontweight='bold')
plt.xlabel('Total Revenue ($)', fontsize=12)
plt.ylabel('Product Name', fontsize=12)
plt.tight_layout()
plt.savefig('chart2_top_products.png', dpi=300)
plt.close()

# --- CHART 3: Top 10 Regions by Revenue ---
top_countries = df.groupby('Country')['TotalRevenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_countries.values, y=top_countries.index, palette='magma')
plt.title('Top 10 Countries by Revenue', fontsize=16, fontweight='bold')
plt.xlabel('Total Revenue ($)', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.tight_layout()
plt.savefig('chart3_top_regions.png', dpi=300)
plt.close()

print("All done! Check your folder for the Excel file and 3 chart images.")