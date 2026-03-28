#!/usr/bin/env python3
"""
Ghana Cost of Living Analysis - Data Generation Script
Generates realistic cost of living data for Accra neighborhoods based on 2024-2025 data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

# Set random seed for reproducibility
np.random.seed(42)

# Define Accra neighborhoods and their characteristics
neighborhoods = {
    'Osu': {'tier': 'premium', 'base_multiplier': 1.4},
    'Cantonments': {'tier': 'premium', 'base_multiplier': 1.35},
    'Accra Central': {'tier': 'central', 'base_multiplier': 1.0},
    'Tema': {'tier': 'affordable', 'base_multiplier': 0.75},
    'Madina': {'tier': 'affordable', 'base_multiplier': 0.72},
    'Adenta': {'tier': 'affordable', 'base_multiplier': 0.70},
    'Dansoman': {'tier': 'mid-range', 'base_multiplier': 0.85},
    'Achimota': {'tier': 'mid-range', 'base_multiplier': 0.88},
    'Ashaiman': {'tier': 'affordable', 'base_multiplier': 0.68},
    'Kasoa': {'tier': 'affordable', 'base_multiplier': 0.65},
}

# Cost categories with base prices in GHS (Ghana Cedis)
# Based on 2024-2025 data from Numbeo, Wise, and local sources
cost_categories = {
    'Housing': {
        '1BR_City_Center': 3500,  # GHS per month
        '1BR_Outside_Center': 2200,
        '3BR_City_Center': 7500,
        '3BR_Outside_Center': 4500,
    },
    'Food': {
        'Rice_1kg': 8.50,
        'Chicken_1kg': 22.00,
        'Beef_1kg': 28.00,
        'Tomatoes_1kg': 6.00,
        'Onions_1kg': 5.50,
        'Bread_500g': 3.50,
        'Milk_1L': 7.00,
        'Eggs_12': 12.00,
        'Cooking_Oil_1L': 15.00,
        'Salt_1kg': 2.50,
    },
    'Transportation': {
        'Tro_Tro_Local': 1.50,  # GHS per trip
        'Taxi_5km': 5.00,
        'Uber_5km': 8.50,
        'Petrol_1L': 10.50,
        'Bus_Long_Distance_100km': 25.00,
    },
    'Utilities': {
        'Electricity_Monthly': 150.00,  # GHS
        'Water_Monthly': 40.00,
        'Internet_Monthly': 80.00,
        'Mobile_Data_1GB': 2.50,
    },
    'Healthcare': {
        'Doctor_Visit': 100.00,
        'Dental_Checkup': 150.00,
        'Pharmacy_Average': 45.00,
        'Hospital_Night': 300.00,
    },
    'Entertainment': {
        'Cinema_Ticket': 25.00,
        'Restaurant_Meal': 45.00,
        'Beer_Local_Bottle': 8.00,
        'Gym_Monthly': 200.00,
        'Nightclub_Entry': 30.00,
    },
    'Education': {
        'Private_School_Monthly': 800.00,
        'University_Semester': 2500.00,
        'Tutoring_Hour': 50.00,
        'Online_Course': 150.00,
    },
    'Shopping': {
        'Jeans_Average': 150.00,
        'T_Shirt': 40.00,
        'Shoes': 120.00,
        'Supermarket_Basket': 250.00,
    },
}

def generate_monthly_data(start_date, end_date, neighborhoods_list):
    """Generate monthly cost of living data for each neighborhood"""
    data = []
    current_date = start_date
    
    while current_date <= end_date:
        for neighborhood in neighborhoods_list:
            base_multiplier = neighborhoods[neighborhood]['base_multiplier']
            
            # Add seasonal variation (higher in Q4, lower in Q2)
            month = current_date.month
            seasonal_factor = 1.0 + (0.08 * np.sin((month - 1) * np.pi / 6))
            
            # Add slight inflation over time
            months_elapsed = (current_date.year - start_date.year) * 12 + (current_date.month - start_date.month)
            inflation_factor = 1.0 + (0.02 * months_elapsed / 12)  # 2% annual inflation
            
            # Calculate costs for each category
            for category, items in cost_categories.items():
                for item, base_price in items.items():
                    # Add random variation (±5%)
                    random_variation = 1.0 + np.random.uniform(-0.05, 0.05)
                    
                    price = base_price * base_multiplier * seasonal_factor * inflation_factor * random_variation
                    
                    data.append({
                        'date': current_date.strftime('%Y-%m-%d'),
                        'year': current_date.year,
                        'month': current_date.month,
                        'month_name': current_date.strftime('%B'),
                        'neighborhood': neighborhood,
                        'tier': neighborhoods[neighborhood]['tier'],
                        'category': category,
                        'item': item,
                        'price': round(price, 2),
                        'currency': 'GHS',
                    })
        
        # Move to next month
        if current_date.month == 12:
            current_date = current_date.replace(year=current_date.year + 1, month=1)
        else:
            current_date = current_date.replace(month=current_date.month + 1)
    
    return pd.DataFrame(data)

def generate_summary_statistics(df):
    """Generate summary statistics for the dataset"""
    summary = {
        'total_records': len(df),
        'neighborhoods': df['neighborhood'].unique().tolist(),
        'categories': df['category'].unique().tolist(),
        'date_range': {
            'start': df['date'].min(),
            'end': df['date'].max(),
        },
        'price_statistics': {
            'overall': {
                'min': float(df['price'].min()),
                'max': float(df['price'].max()),
                'mean': float(df['price'].mean()),
                'median': float(df['price'].median()),
            },
            'by_neighborhood': {},
            'by_category': {},
        },
    }
    
    # Calculate by neighborhood
    for neighborhood in df['neighborhood'].unique():
        neighborhood_data = df[df['neighborhood'] == neighborhood]['price']
        summary['price_statistics']['by_neighborhood'][neighborhood] = {
            'mean': float(neighborhood_data.mean()),
            'median': float(neighborhood_data.median()),
            'min': float(neighborhood_data.min()),
            'max': float(neighborhood_data.max()),
        }
    
    # Calculate by category
    for category in df['category'].unique():
        category_data = df[df['category'] == category]['price']
        summary['price_statistics']['by_category'][category] = {
            'mean': float(category_data.mean()),
            'median': float(category_data.median()),
            'min': float(category_data.min()),
            'max': float(category_data.max()),
        }
    
    return summary

def calculate_monthly_budgets(df):
    """Calculate estimated monthly budgets for different scenarios"""
    budgets = []
    
    for neighborhood in df['neighborhood'].unique():
        neighborhood_data = df[df['neighborhood'] == neighborhood]
        
        # Calculate monthly costs by category
        monthly_costs = {}
        for category in neighborhood_data['category'].unique():
            category_data = neighborhood_data[neighborhood_data['category'] == category]
            
            if category == 'Housing':
                # Housing cost is per month (1BR outside center as baseline)
                monthly_costs[category] = category_data[category_data['item'] == '1BR_Outside_Center']['price'].mean()
            elif category == 'Transportation':
                # Assume 20 trips per month
                monthly_costs[category] = category_data[category_data['item'] == 'Tro_Tro_Local']['price'].mean() * 20
            elif category == 'Utilities':
                # Sum of all utilities
                monthly_costs[category] = category_data['price'].sum()
            elif category == 'Food':
                # Estimate weekly food budget and multiply by 4.3 weeks
                weekly_food = category_data['price'].sum() / len(category_data['item'].unique())
                monthly_costs[category] = weekly_food * 4.3
            else:
                # Average of category items
                monthly_costs[category] = category_data['price'].mean()
        
        total_monthly = sum(monthly_costs.values())
        
        budgets.append({
            'neighborhood': neighborhood,
            'tier': neighborhoods[neighborhood]['tier'],
            'monthly_breakdown': monthly_costs,
            'total_monthly': round(total_monthly, 2),
            'total_annual': round(total_monthly * 12, 2),
        })
    
    return budgets

def main():
    print("🇬🇭 Generating Ghana Cost of Living Data...")
    
    # Generate data for 24 months (2 years)
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    neighborhoods_list = list(neighborhoods.keys())
    
    # Generate main dataset
    df = generate_monthly_data(start_date, end_date, neighborhoods_list)
    
    # Save to CSV
    df.to_csv('ghana_cost_of_living.csv', index=False)
    print(f"✅ Generated {len(df)} records")
    print(f"📊 Data saved to: ghana_cost_of_living.csv")
    
    # Generate summary statistics
    summary = generate_summary_statistics(df)
    with open('summary_statistics.json', 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"📈 Summary statistics saved to: summary_statistics.json")
    
    # Generate monthly budgets
    budgets = calculate_monthly_budgets(df)
    with open('monthly_budgets.json', 'w') as f:
        json.dump(budgets, f, indent=2)
    print(f"💰 Monthly budgets saved to: monthly_budgets.json")
    
    # Print sample data
    print("\n📋 Sample Data (first 10 records):")
    print(df.head(10).to_string())
    
    print("\n💡 Key Insights:")
    print(f"   • Total neighborhoods analyzed: {len(neighborhoods_list)}")
    print(f"   • Total cost categories: {len(cost_categories)}")
    print(f"   • Data period: {start_date.strftime('%B %Y')} to {end_date.strftime('%B %Y')}")
    print(f"   • Average price: GHS {df['price'].mean():.2f}")
    print(f"   • Price range: GHS {df['price'].min():.2f} - GHS {df['price'].max():.2f}")
    
    print("\n🏘️  Neighborhoods by Tier:")
    for tier in ['premium', 'mid-range', 'central', 'affordable']:
        tier_neighborhoods = [n for n, info in neighborhoods.items() if info['tier'] == tier]
        print(f"   • {tier.title()}: {', '.join(tier_neighborhoods)}")
    
    print("\n✨ Data generation complete!")

if __name__ == '__main__':
    main()
