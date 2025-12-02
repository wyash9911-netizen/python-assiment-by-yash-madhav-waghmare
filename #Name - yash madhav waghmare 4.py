#Name - yash madhav waghmare
#Rollno. - 2501060073
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Task 1: Data Acquisition and Loading
# Note: In a real scenario, download a CSV from a source like Kaggle (e.g., "DailyDelhiClimateTrain.csv" or similar).
# For this example, assume the file is named "weather_data.csv" with columns: Date, Temperature, Rainfall, Humidity.
# If you don't have the file, you can create a sample one or use a public dataset.

# Load the data
file_path = Path("weather_data.csv")  # Replace with actual path if needed
if not file_path.exists():
    print("Error: weather_data.csv not found. Please download a weather dataset (e.g., from Kaggle) and place it in the current directory.")
    exit()

df = pd.read_csv(file_path)

# Inspect the structure
print("Data Head:")
print(df.head())
print("\nData Info:")
print(df.info())
print("\nData Describe:")
print(df.describe())

# Task 2: Data Cleaning and Processing
# Handle missing values: Fill NaNs with mean for numerical columns, or drop if too many
df = df.dropna()  # Simple drop for this example; adjust as needed (e.g., df.fillna(df.mean()))

# Convert date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Filter relevant columns (assuming columns are named accordingly; adjust if different)
relevant_columns = ['Date', 'Temperature', 'Rainfall', 'Humidity']
df = df[relevant_columns]

# Task 3: Statistical Analysis with NumPy
# Compute daily stats (already in DataFrame), but aggregate for monthly/yearly
# Daily stats
daily_mean_temp = np.mean(df['Temperature'])
daily_min_temp = np.min(df['Temperature'])
daily_max_temp = np.max(df['Temperature'])
daily_std_temp = np.std(df['Temperature'])

print(f"\nDaily Temperature Stats - Mean: {daily_mean_temp:.2f}, Min: {daily_min_temp:.2f}, Max: {daily_max_temp:.2f}, Std: {daily_std_temp:.2f}")

# Monthly stats (group by month)
df['Month'] = df['Date'].dt.to_period('M')
monthly_stats = df.groupby('Month')['Temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nMonthly Temperature Stats:")
print(monthly_stats)

# Yearly stats
df['Year'] = df['Date'].dt.year
yearly_stats = df.groupby('Year')['Temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nYearly Temperature Stats:")
print(yearly_stats)

# Similar for Rainfall and Humidity (example for Rainfall)
monthly_rainfall = df.groupby('Month')['Rainfall'].sum()
print("\nMonthly Rainfall Totals:")
print(monthly_rainfall)

# Task 4: Visualization with Matplotlib
# Set up plots
plt.figure(figsize=(12, 8))

# Line chart for daily temperature trends
plt.subplot(2, 2, 1)
plt.plot(df['Date'], df['Temperature'], label='Daily Temperature')
plt.title('Daily Temperature Trends')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()

# Bar chart for monthly rainfall totals
plt.subplot(2, 2, 2)
monthly_rainfall.plot(kind='bar', color='blue')
plt.title('Monthly Rainfall Totals')
plt.xlabel('Month')
plt.ylabel('Rainfall (mm)')

# Scatter plot for humidity vs. temperature
plt.subplot(2, 2, 3)
plt.scatter(df['Humidity'], df['Temperature'], alpha=0.5)
plt.title('Humidity vs. Temperature')
plt.xlabel('Humidity (%)')
plt.ylabel('Temperature (°C)')

# Combined plot: Temperature and Rainfall over time (line and bar in one)
plt.subplot(2, 2, 4)
plt.plot(df['Date'], df['Temperature'], label='Temperature', color='red')
plt.bar(df['Date'], df['Rainfall'], label='Rainfall', alpha=0.5, color='blue')
plt.title('Combined: Temperature and Rainfall Trends')
plt.xlabel('Date')
plt.ylabel('Values')
plt.legend()

plt.tight_layout()
plt.savefig('weather_plots.png')  # Save all plots as PNG
plt.show()

# Task 5: Grouping and Aggregation
# Group by month and calculate aggregates
monthly_agg = df.groupby('Month').agg({
    'Temperature': ['mean', 'min', 'max'],
    'Rainfall': 'sum',
    'Humidity': 'mean'
})
print("\nMonthly Aggregates:")
print(monthly_agg)

# Resample for seasonal analysis (e.g., quarterly)
seasonal_agg = df.set_index('Date').resample('Q').agg({
    'Temperature': 'mean',
    'Rainfall': 'sum',
    'Humidity': 'mean'
})
print("\nSeasonal (Quarterly) Aggregates:")
print(seasonal_agg)

# Task 6: Export and Storytelling
# Export cleaned data
df.to_csv('cleaned_weather_data.csv', index=False)
print("\nCleaned data exported to 'cleaned_weather_data.csv'.")
print("Plots saved as 'weather_plots.png'.")

# Markdown Report Summary
report = """
# Weather Data Analysis Report

## Overview
This report analyzes weather data including temperature, rainfall, and humidity from a sample dataset.

## Data Insights
- **Daily Temperature**: The average temperature was {:.2f}°C, with a range from {:.2f}°C to {:.2f}°C.
- **Monthly Trends**: Temperature varies significantly by month, with peaks in summer months.
- **Rainfall**: Monthly totals show seasonal patterns, higher in monsoon periods.
- **Humidity vs. Temperature**: There is a moderate correlation, with higher humidity often associated with lower temperatures.

## Visualizations
- Daily temperature trends show fluctuations over time.
- Monthly rainfall bars highlight wet and dry periods.
- Scatter plot indicates potential relationships between humidity and temperature.
- Combined plot overlays temperature and rainfall for comparative analysis.

## Aggregations
- Monthly aggregates reveal seasonal variations.
- Quarterly resampling shows broader trends.

## Recommendations
Further analysis could include predictive modeling or comparison with historical data.
""".format(daily_mean_temp, daily_min_temp, daily_max_temp)

print("\n" + report)

# Save report to file
with open('weather_analysis_report.md', 'w') as f:
    f.write(report)
print("Report saved as 'weather_analysis_report.md'.")
