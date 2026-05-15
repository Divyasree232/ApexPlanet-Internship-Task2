"""
COMPLETE EDA SCRIPT - CAFE SALES DATASET
For APEX PLANET Internship - Task 2
FULLY WORKING VERSION
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# Set style for professional-looking charts
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# ============================================
# CREATE OUTPUT FOLDER
# ============================================
if not os.path.exists('outputs'):
    os.makedirs('outputs')
    print("✅ Created outputs folder")

# ============================================
# LOAD THE DATA
# ============================================
print("Loading data...")
df = pd.read_csv('data/cafe_sales_cleaned.csv')

# Convert date column (it's already in day-month-year format)
df['transaction_date'] = pd.to_datetime(df['transaction_date'], format='%d-%m-%Y')
print("✅ Data loaded successfully!")

print("=" * 70)
print("EXPLORATORY DATA ANALYSIS - CAFE SALES DATASET")
print("=" * 70)

# ============================================
# SECTION 1: DATA OVERVIEW
# ============================================
print("\n📋 SECTION 1: DATA OVERVIEW")
print("-" * 50)
print(f"Dataset Shape: {df.shape[0]:,} rows, {df.shape[1]} columns")
print(f"Date Range: {df['transaction_date'].min()} to {df['transaction_date'].max()}")
print(f"Total Revenue: ${df['total_spent'].sum():,.2f}")
print(f"Average Transaction: ${df['total_spent'].mean():.2f}")
print(f"Total Transactions: {len(df):,}")

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# ============================================
# SECTION 2: DESCRIPTIVE STATISTICS
# ============================================
print("\n📊 SECTION 2: DESCRIPTIVE STATISTICS")
print("-" * 50)

print("\nNumerical Columns Summary:")
numerical_cols = ['quantity', 'price_per_unit', 'total_spent']
print(df[numerical_cols].describe())

print("\nCategorical Columns Summary:")
categorical_cols = ['item', 'payment_method', 'location', 'item_category', 'price_category', 'value_category']
for col in categorical_cols:
    if col in df.columns:
        print(f"\n{col.upper()}:")
        print(df[col].value_counts().head(5))

# ============================================
# SECTION 3: GENERATE ALL VISUALIZATIONS
# ============================================
print("\n📈 SECTION 3: GENERATING VISUALIZATIONS")
print("-" * 50)

# Create a large figure with multiple subplots
fig = plt.figure(figsize=(20, 16))

# Plot 1: Top 10 Products by Revenue
ax1 = plt.subplot(3, 3, 1)
product_revenue = df.groupby('item')['total_spent'].sum().sort_values(ascending=True).tail(10)
colors1 = plt.cm.RdYlGn_r(np.linspace(0, 1, len(product_revenue)))
ax1.barh(product_revenue.index, product_revenue.values, color=colors1)
ax1.set_xlabel('Revenue ($)', fontsize=11)
ax1.set_title('Top 10 Products by Revenue', fontsize=12, fontweight='bold')
for i, v in enumerate(product_revenue.values):
    ax1.text(v + 100, i, f'${v:,.0f}', va='center', fontsize=9)

# Plot 2: Monthly Revenue Trend
ax2 = plt.subplot(3, 3, 2)
monthly_revenue = df.groupby('month')['total_spent'].sum()
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
monthly_revenue = monthly_revenue.reindex(month_order)
ax2.plot(range(len(monthly_revenue)), monthly_revenue.values, marker='o', linewidth=2, 
         markersize=8, color='darkblue')
ax2.fill_between(range(len(monthly_revenue)), monthly_revenue.values, alpha=0.3)
ax2.set_xticks(range(len(month_order)))
ax2.set_xticklabels([m[:3] for m in month_order], rotation=45)
ax2.set_xlabel('Month', fontsize=11)
ax2.set_ylabel('Revenue ($)', fontsize=11)
ax2.set_title('Monthly Revenue Trend', fontsize=12, fontweight='bold')
for i, v in enumerate(monthly_revenue.values):
    if not pd.isna(v):
        ax2.text(i, v + 100, f'${v:,.0f}', ha='center', fontsize=8)

# Plot 3: Payment Method Distribution
ax3 = plt.subplot(3, 3, 3)
payment_counts = df['payment_method'].value_counts()
colors3 = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
ax3.pie(payment_counts.values, labels=payment_counts.index, autopct='%1.1f%%', 
        startangle=90, colors=colors3[:len(payment_counts)])
ax3.set_title('Payment Method Distribution', fontsize=12, fontweight='bold')

# Plot 4: Transaction Value Distribution
ax4 = plt.subplot(3, 3, 4)
ax4.hist(df['total_spent'], bins=30, edgecolor='black', alpha=0.7, color='coral')
ax4.axvline(df['total_spent'].mean(), color='red', linestyle='dashed', linewidth=2, 
            label=f'Mean: ${df["total_spent"].mean():.2f}')
ax4.axvline(df['total_spent'].median(), color='green', linestyle='dashed', linewidth=2, 
            label=f'Median: ${df["total_spent"].median():.2f}')
ax4.set_xlabel('Transaction Value ($)', fontsize=11)
ax4.set_ylabel('Frequency', fontsize=11)
ax4.set_title('Transaction Value Distribution', fontsize=12, fontweight='bold')
ax4.legend()

# Plot 5: Transactions by Day of Week
ax5 = plt.subplot(3, 3, 5)
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_counts = df['day_of_week'].value_counts().reindex(day_order)
bars = ax5.bar(day_counts.index, day_counts.values, color='forestgreen')
ax5.set_xlabel('Day of Week', fontsize=11)
ax5.set_ylabel('Number of Transactions', fontsize=11)
ax5.set_title('Transactions by Day of Week', fontsize=12, fontweight='bold')
ax5.tick_params(axis='x', rotation=45)
for bar, val in zip(bars, day_counts.values):
    if not pd.isna(val):
        ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20, 
                 f'{int(val):,}', ha='center', fontweight='bold', fontsize=9)

# Plot 6: Average Transaction by Item Category
ax6 = plt.subplot(3, 3, 6)
avg_by_category = df.groupby('item_category')['total_spent'].mean().sort_values()
colors6 = plt.cm.Purples(np.linspace(0.4, 0.9, len(avg_by_category)))
ax6.barh(avg_by_category.index, avg_by_category.values, color=colors6)
ax6.set_xlabel('Average Transaction ($)', fontsize=11)
ax6.set_title('Average Spend by Item Category', fontsize=12, fontweight='bold')
for i, v in enumerate(avg_by_category.values):
    ax6.text(v + 0.1, i, f'${v:.2f}', va='center', fontsize=9)

# Plot 7: Weekend vs Weekday Revenue
ax7 = plt.subplot(3, 3, 7)
weekend_revenue = df.groupby('is_weekend')['total_spent'].sum()
labels = ['Weekday', 'Weekend']
bars = ax7.bar(labels, weekend_revenue.values, color=['steelblue', 'orange'])
ax7.set_ylabel('Revenue ($)', fontsize=11)
ax7.set_title('Weekend vs Weekday Revenue', fontsize=12, fontweight='bold')
for bar, val in zip(bars, weekend_revenue.values):
    ax7.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200, 
             f'${val:,.0f}', ha='center', fontweight='bold', fontsize=10)

# Plot 8: Price Category Distribution
ax8 = plt.subplot(3, 3, 8)
price_cat = df['price_category'].value_counts()
bars = ax8.bar(price_cat.index, price_cat.values, color='gold')
ax8.set_xlabel('Price Category', fontsize=11)
ax8.set_ylabel('Count', fontsize=11)
ax8.set_title('Price Category Distribution', fontsize=12, fontweight='bold')
for bar, val in zip(bars, price_cat.values):
    ax8.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50, 
             f'{val:,}', ha='center', fontweight='bold', fontsize=10)

# Plot 9: Correlation Heatmap
ax9 = plt.subplot(3, 3, 9)
corr_matrix = df[['quantity', 'price_per_unit', 'total_spent']].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, ax=ax9, fmt='.2f', cbar_kws={'shrink': 0.8})
ax9.set_title('Correlation Heatmap', fontsize=12, fontweight='bold')

plt.suptitle('CAFE SALES ANALYTICS DASHBOARD', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('outputs/eda_complete_dashboard.png', dpi=200, bbox_inches='tight')
print("✅ Complete EDA dashboard saved to: outputs/eda_complete_dashboard.png")
plt.show()

# ============================================
# SECTION 4: MULTIVARIATE ANALYSIS
# ============================================
print("\n📊 SECTION 4: MULTIVARIATE ANALYSIS")
print("-" * 50)

# Create additional visualizations
fig2, axes = plt.subplots(2, 2, figsize=(14, 12))

# Box plot: Price by Category
sns.boxplot(data=df, x='item_category', y='price_per_unit', ax=axes[0,0])
axes[0,0].set_title('Price Distribution by Item Category', fontsize=12, fontweight='bold')
axes[0,0].tick_params(axis='x', rotation=45)

# Scatter: Quantity vs Total Spent
sample_df = df.sample(min(1000, len(df)))
axes[0,1].scatter(sample_df['quantity'], sample_df['total_spent'], alpha=0.5, c='darkgreen')
axes[0,1].set_xlabel('Quantity')
axes[0,1].set_ylabel('Total Spent ($)')
axes[0,1].set_title('Quantity vs Total Spent', fontsize=12, fontweight='bold')

# Pivot table heatmap
pivot_data = pd.pivot_table(df, values='total_spent', index='day_of_week', 
                             columns='item_category', aggfunc='sum', fill_value=0)
pivot_data = pivot_data.reindex(day_order)
sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=axes[1,0])
axes[1,0].set_title('Revenue Heatmap: Day vs Category', fontsize=12, fontweight='bold')

# Bar plot: Location by Payment Method
if 'location' in df.columns and 'payment_method' in df.columns:
    location_payment = pd.crosstab(df['location'], df['payment_method'])
    location_payment.plot(kind='bar', ax=axes[1,1])
    axes[1,1].set_title('Payment Methods by Location', fontsize=12, fontweight='bold')
    axes[1,1].set_xlabel('Location')
    axes[1,1].set_ylabel('Transaction Count')
    axes[1,1].tick_params(axis='x', rotation=45)
    axes[1,1].legend(title='Payment Method')

plt.tight_layout()
plt.savefig('outputs/eda_multivariate_analysis.png', dpi=150, bbox_inches='tight')
print("✅ Multivariate analysis saved to: outputs/eda_multivariate_analysis.png")
plt.show()

# ============================================
# SECTION 5: KEY INSIGHTS & STATISTICS
# ============================================
print("\n💡 SECTION 5: KEY INSIGHTS & RECOMMENDATIONS")
print("-" * 50)

# Calculate key statistics
total_revenue = df['total_spent'].sum()
avg_transaction = df['total_spent'].mean()
top_product = df.groupby('item')['total_spent'].sum().idxmax()
top_product_revenue = df.groupby('item')['total_spent'].sum().max()
top_product_pct = (top_product_revenue / total_revenue) * 100

# Month with highest revenue
monthly_rev = df.groupby('month')['total_spent'].sum()
peak_month = monthly_rev.idxmax()
peak_month_revenue = monthly_rev.max()

# Day with most transactions
day_counts = df['day_of_week'].value_counts()
peak_day = day_counts.idxmax()
peak_day_count = day_counts.max()

# Payment method preference
top_payment = df['payment_method'].value_counts().idxmax()
top_payment_pct = (df['payment_method'].value_counts().max() / len(df)) * 100

# Weekend analysis
weekend_transactions = df[df['is_weekend'] == True].shape[0]
weekday_transactions = df[df['is_weekend'] == False].shape[0]
weekend_uplift = ((weekend_transactions - weekday_transactions) / weekday_transactions) * 100

print(f"""
📈 KEY METRICS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
│ Total Revenue:          ${total_revenue:,.2f}
│ Average Transaction:    ${avg_transaction:.2f}
│ Total Transactions:     {len(df):,}
│
🏆 TOP PERFORMERS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
│ Top Product:            {top_product} (${top_product_revenue:,.0f} - {top_product_pct:.1f}% of revenue)
│ Peak Month:             {peak_month} (${peak_month_revenue:,.0f})
│ Busiest Day:            {peak_day} ({peak_day_count:,} transactions)
│
💳 CUSTOMER BEHAVIOR:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
│ Preferred Payment:      {top_payment} ({top_payment_pct:.1f}% of transactions)
│ Weekend Uplift:         {weekend_uplift:.1f}% more transactions on weekends
""")

# Value category breakdown
print("\n📊 CUSTOMER SEGMENTATION (by transaction value):")
print("-" * 50)
value_segments = df.groupby('value_category').agg({
    'total_spent': ['count', 'sum', 'mean']
}).round(2)
print(value_segments)

# ============================================
# SECTION 6: BUSINESS RECOMMENDATIONS
# ============================================
print("\n🎯 TOP 5 BUSINESS RECOMMENDATIONS:")
print("=" * 50)
print("""
1. 📈 WEEKEND PROMOTIONS
   → Weekend transactions are {:.0f}% higher than weekdays
   → Launch "Weekend Special" combo deals
   → Increase weekend staffing by 20%

2. 💳 DIGITAL WALLET LOYALTY PROGRAM
   → {:.1f}% of customers use Digital Wallet
   → Implement points system for digital payments
   → Offer exclusive digital-only discounts

3. 🥪 BUNDLE STRATEGY
   → {} generates {:.1f}% of total revenue
   → Create combo: {} + Coffee/Juice
   → Price combos at $12.99 (15% discount)

4. 📅 HOLIDAY CAMPAIGNS
   → {} is peak month (${:,.0f} revenue)
   → Plan December holiday specials
   → Launch "12 Days of Christmas" promotion

5. 📊 DATA QUALITY IMPROVEMENT
   → Missing values detected in some fields
   → Implement mandatory fields at POS
   → Add customer feedback collection
""".format(
    weekend_uplift,
    top_payment_pct,
    top_product, top_product_pct,
    top_product,
    peak_month, peak_month_revenue
))

# ============================================
# SECTION 7: EXPORT RESULTS
# ============================================
print("\n📁 EXPORTING RESULTS...")
print("-" * 50)

# Export summary to CSV
summary_data = {
    'Metric': ['Total Revenue', 'Average Transaction', 'Total Transactions', 
               'Top Product', 'Top Product Revenue', 'Peak Month', 'Peak Month Revenue',
               'Busiest Day', 'Preferred Payment', 'Weekend Uplift'],
    'Value': [f'${total_revenue:,.2f}', f'${avg_transaction:.2f}', f'{len(df):,}',
              top_product, f'${top_product_revenue:,.0f}', peak_month, f'${peak_month_revenue:,.0f}',
              peak_day, f'{top_payment} ({top_payment_pct:.1f}%)', f'{weekend_uplift:.1f}%']
}
summary_df = pd.DataFrame(summary_data)
summary_df.to_csv('outputs/eda_summary.csv', index=False)
print("✅ Summary exported to: outputs/eda_summary.csv")

# Export product performance
product_performance = df.groupby('item').agg({
    'total_spent': 'sum',
    'transaction_id': 'count',
    'quantity': 'sum',
    'price_per_unit': 'mean'
}).round(2).sort_values('total_spent', ascending=False)
product_performance.to_csv('outputs/product_performance.csv')
print("✅ Product performance exported to: outputs/product_performance.csv")

print("\n" + "=" * 70)
print("✅ EDA COMPLETED SUCCESSFULLY!")
print("=" * 70)
print("\n📂 Check the 'outputs' folder for all generated files:")
print("   • eda_complete_dashboard.png - Main dashboard with 9 charts")
print("   • eda_multivariate_analysis.png - Advanced analysis charts")
print("   • eda_summary.csv - Key metrics summary")
print("   • product_performance.csv - Detailed product analysis")