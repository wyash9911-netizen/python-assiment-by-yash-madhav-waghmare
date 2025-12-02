#Name - yash madhav waghmare
#Rollno. - 2501060073
#Course - Programming for Problem Solving using Python
#Program - BCA (AI & DS)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import logging
import os

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Task 3: Object-Oriented Modeling
class MeterReading:
    def __init__(self, timestamp, kwh):
        self.timestamp = pd.to_datetime(timestamp)
        self.kwh = kwh

class Building:
    def __init__(self, name):
        self.name = name
        self.meter_readings = []

    def add_reading(self, reading):
        self.meter_readings.append(reading)

    def calculate_total_consumption(self):
        return sum(reading.kwh for reading in self.meter_readings)

    def generate_report(self):
        if not self.meter_readings:
            return f"No data for {self.name}."
        total = self.calculate_total_consumption()
        avg = total / len(self.meter_readings)
        return f"Building: {self.name}, Total Consumption: {total:.2f} kWh, Average: {avg:.2f} kWh"

class BuildingManager:
    def __init__(self):
        self.buildings = {}

    def add_building(self, name):
        if name not in self.buildings:
            self.buildings[name] = Building(name)

    def add_reading_to_building(self, building_name, reading):
        self.add_building(building_name)
        self.buildings[building_name].add_reading(reading)

    def get_all_readings_df(self):
        data = []
        for building_name, building in self.buildings.items():
            for reading in building.meter_readings:
                data.append({
                    'building': building_name,
                    'timestamp': reading.timestamp,
                    'kwh': reading.kwh
                })
        return pd.DataFrame(data)

# Task 1: Data Ingestion and Validation
def load_and_combine_data(data_dir="data"):
    """Load multiple CSV files, combine into one DataFrame, handle exceptions."""
    data_path = Path(data_dir)
    if not data_path.exists():
        logging.error(f"Data directory '{data_dir}' not found.")
        return pd.DataFrame()

    df_combined = pd.DataFrame()
    for csv_file in data_path.glob("*.csv"):
        try:
            df = pd.read_csv(csv_file, on_bad_lines='skip')  # Skip bad lines
            # Assume filename format: BuildingName_Month.csv, e.g., BuildingA_Jan.csv
            parts = csv_file.stem.split('_')
            if len(parts) >= 2:
                building_name = parts[0]
                month = parts[1]
                df['building'] = building_name
                df['month'] = month
            else:
                df['building'] = 'Unknown'
                df['month'] = 'Unknown'
            df_combined = pd.concat([df_combined, df], ignore_index=True)
            logging.info(f"Loaded {csv_file.name}")
        except FileNotFoundError:
            logging.error(f"File {csv_file.name} not found.")
        except Exception as e:
            logging.error(f"Error loading {csv_file.name}: {e}")
    
    # Ensure timestamp is datetime
    if 'timestamp' in df_combined.columns:
        df_combined['timestamp'] = pd.to_datetime(df_combined['timestamp'], errors='coerce')
        df_combined = df_combined.dropna(subset=['timestamp'])  # Drop invalid timestamps
    
    return df_combined

# Task 2: Core Aggregation Logic
def calculate_daily_totals(df):
    """Calculate daily totals."""
    df['date'] = df['timestamp'].dt.date
    daily_totals = df.groupby(['building', 'date'])['kwh'].sum().reset_index()
    return daily_totals

def calculate_weekly_aggregates(df):
    """Calculate weekly aggregates."""
    df.set_index('timestamp', inplace=True)
    weekly_agg = df.resample('W').agg({'kwh': 'sum'}).reset_index()
    return weekly_agg

def building_wise_summary(df):
    """Building-wise summary: mean, min, max, total."""
    summary = df.groupby('building')['kwh'].agg(['mean', 'min', 'max', 'sum']).reset_index()
    return summary

# Task 4: Visual Output with Matplotlib
def create_dashboard(df_combined, daily_totals, weekly_agg, summary):
    """Create a dashboard with trend line, bar chart, and scatter plot."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Trend Line: Daily consumption over time for all buildings
    axes[0, 0].plot(df_combined['timestamp'], df_combined['kwh'], label='Consumption')
    axes[0, 0].set_title('Daily Consumption Trend')
    axes[0, 0].set_xlabel('Time')
    axes[0, 0].set_ylabel('kWh')
    axes[0, 0].legend()
    
    # Bar Chart: Average weekly usage across buildings
    avg_weekly = weekly_agg.groupby('building')['kwh'].mean() if 'building' in weekly_agg.columns else weekly_agg['kwh']
    avg_weekly.plot(kind='bar', ax=axes[0, 1])
    axes[0, 1].set_title('Average Weekly Usage by Building')
    axes[0, 1].set_xlabel('Building')
    axes[0, 1].set_ylabel('Average kWh')
    
    # Scatter Plot: Peak-hour consumption (assume peak hours are 18-22, or just plot kwh vs time)
    # For simplicity, scatter kwh vs hour of day
    df_combined['hour'] = df_combined['timestamp'].dt.hour
    axes[1, 0].scatter(df_combined['hour'], df_combined['kwh'], alpha=0.5)
    axes[1, 0].set_title('Consumption vs. Hour of Day')
    axes[1, 0].set_xlabel('Hour')
    axes[1, 0].set_ylabel('kWh')
    
    # Summary Table as Text (optional, or leave empty)
    axes[1, 1].axis('off')
    axes[1, 1].text(0.1, 0.5, summary.to_string(), fontsize=10, verticalalignment='center')
    
    plt.tight_layout()
    plt.savefig('dashboard.png')
    plt.show()

# Task 5: Persistence and Executive Summary
def export_data(df_combined, summary):
    """Export cleaned data and summary."""
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    df_combined.to_csv(output_dir / "cleaned_energy_data.csv", index=False)
    summary.to_csv(output_dir / "building_summary.csv", index=False)
    
    # Executive Summary
    total_consumption = df_combined['kwh'].sum()
    highest_building = summary.loc[summary['sum'].idxmax()]['building']
    peak_time = df_combined.loc[df_combined['kwh'].idxmax()]['timestamp']
    weekly_trend = "Weekly aggregates show varying consumption patterns."
    daily_trend = "Daily totals indicate usage spikes."
    
    summary_text = f"""
Executive Summary:
- Total Campus Consumption: {total_consumption:.2f} kWh
- Highest-Consuming Building: {highest_building}
- Peak Load Time: {peak_time}
- Weekly Trends: {weekly_trend}
- Daily Trends: {daily_trend}
"""
    with open(output_dir / "summary.txt", "w") as f:
        f.write(summary_text)
    
    print(summary_text)

# Main Execution
def main():
    # Load data
    df_combined = load_and_combine_data()
    if df_combined.empty:
        logging.error("No data loaded. Exiting.")
        return
    
    # Populate OOP structures
    manager = BuildingManager()
    for _, row in df_combined.iterrows():
        reading = MeterReading(row['timestamp'], row['kwh'])
        manager.add_reading_to_building(row['building'], reading)
    
    # Aggregations
    daily_totals = calculate_daily_totals(df_combined.copy())
    weekly_agg = calculate_weekly_aggregates(df_combined.copy())
    summary = building_wise_summary(df_combined)
    
    # Visualizations
    create_dashboard(df_combined, daily_totals, weekly_agg, summary)
    
    # Exports and Summary
    export_data(df_combined, summary)

if __name__ == "__main__":
    main()
