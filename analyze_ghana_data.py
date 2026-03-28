#!/usr/bin/env python3
"""
Ghana Cost of Living Analysis - Comprehensive Analysis Script
Performs detailed analysis of cost trends, affordability, and insights
"""

import pandas as pd
import numpy as np
import json
from datetime import datetime

def load_data():
    """Load the generated dataset"""
    df = pd.read_csv('ghana_cost_of_living.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

def analyze_neighborhood_costs(df):
    """Analyze average costs by neighborhood"""
    print("\n" + "="*80)
    print("🏘️  NEIGHBORHOOD COST ANALYSIS")
    print("="*80)
    
    neighborhood_stats = []
    
    for neighborhood in sorted(df['neighborhood'].unique()):
        neighborhood_data = df[df['neighborhood'] == neighborhood]
        
        # Calculate average cost by category
        category_costs = {}
        for category in df['category'].unique():
            category_data = neighborhood_data[neighborhood_data['category'] == category]
            avg_cost = category_data['price'].mean()
            category_costs[category] = round(avg_cost, 2)
        
        # Calculate total average
        total_avg = neighborhood_data['price'].mean()
        
        # Get tier
        tier = neighborhood_data['tier'].iloc[0]
        
        neighborhood_stats.append({
            'neighborhood': neighborhood,
            'tier': tier,
            'average_price': round(total_avg, 2),
            'category_breakdown': category_costs,
        })
        
        print(f"\n📍 {neighborhood.upper()} ({tier.title()})")
        print(f"   Average Price: GHS {total_avg:.2f}")
        print(f"   Category Breakdown:")
        for category, cost in sorted(category_costs.items(), key=lambda x: x[1], reverse=True):
            print(f"      • {category}: GHS {cost:.2f}")
    
    return neighborhood_stats

def analyze_category_trends(df):
    """Analyze price trends by category"""
    print("\n" + "="*80)
    print("📊 CATEGORY COST ANALYSIS")
    print("="*80)
    
    category_stats = []
    
    for category in sorted(df['category'].unique()):
        category_data = df[df['category'] == category]
        
        # Calculate statistics
        avg_price = category_data['price'].mean()
        min_price = category_data['price'].min()
        max_price = category_data['price'].max()
        std_dev = category_data['price'].std()
        
        # Calculate trend (compare first half to second half)
        first_half = category_data[category_data['date'] < '2023-07-01']['price'].mean()
        second_half = category_data[category_data['date'] >= '2023-07-01']['price'].mean()
        trend_pct = ((second_half - first_half) / first_half * 100) if first_half > 0 else 0
        
        category_stats.append({
            'category': category,
            'average_price': round(avg_price, 2),
            'min_price': round(min_price, 2),
            'max_price': round(max_price, 2),
            'std_deviation': round(std_dev, 2),
            'trend_percent': round(trend_pct, 2),
            'num_items': len(category_data['item'].unique()),
        })
        
        trend_arrow = "📈" if trend_pct > 0 else "📉" if trend_pct < 0 else "➡️"
        print(f"\n💰 {category.upper()}")
        print(f"   Average Price: GHS {avg_price:.2f}")
        print(f"   Price Range: GHS {min_price:.2f} - GHS {max_price:.2f}")
        print(f"   Std Deviation: GHS {std_dev:.2f}")
        print(f"   Trend: {trend_arrow} {trend_pct:+.2f}%")
        print(f"   Items Tracked: {len(category_data['item'].unique())}")
    
    return category_stats

def analyze_affordability(df):
    """Analyze affordability metrics"""
    print("\n" + "="*80)
    print("💵 AFFORDABILITY ANALYSIS")
    print("="*80)
    
    # Estimate average salary (based on Ghana data)
    average_salary = 3500  # GHS per month (approximate)
    
    affordability_data = []
    
    for neighborhood in sorted(df['neighborhood'].unique()):
        neighborhood_data = df[df['neighborhood'] == neighborhood]
        
        # Calculate monthly budget estimate
        housing_cost = neighborhood_data[neighborhood_data['category'] == 'Housing']['price'].mean()
        food_data = neighborhood_data[neighborhood_data['category'] == 'Food']
        food_cost = food_data['price'].sum() / len(food_data['item'].unique()) * 4.3
        transport_cost = neighborhood_data[neighborhood_data['category'] == 'Transportation']['price'].mean() * 20
        utilities_cost = neighborhood_data[neighborhood_data['category'] == 'Utilities']['price'].sum()
        other_cost = (neighborhood_data[neighborhood_data['category'].isin(['Healthcare', 'Entertainment', 'Shopping'])]['price'].mean() * 3) * 30
        
        total_monthly = housing_cost + food_cost + transport_cost + utilities_cost + other_cost
        affordability_ratio = (total_monthly / average_salary) * 100
        
        affordability_data.append({
            'neighborhood': neighborhood,
            'estimated_monthly_cost': round(total_monthly, 2),
            'affordability_ratio': round(affordability_ratio, 2),
            'affordable': 'Yes' if affordability_ratio < 100 else 'No',
        })
        
        status = "✅ Affordable" if affordability_ratio < 100 else "⚠️ Challenging"
        print(f"\n📍 {neighborhood}")
        print(f"   Estimated Monthly Cost: GHS {total_monthly:.2f}")
        print(f"   Affordability Ratio: {affordability_ratio:.1f}% of average salary")
        print(f"   Status: {status}")
    
    return affordability_data

def analyze_tier_comparison(df):
    """Compare costs across neighborhood tiers"""
    print("\n" + "="*80)
    print("🏆 TIER COMPARISON ANALYSIS")
    print("="*80)
    
    tier_stats = []
    
    for tier in ['premium', 'mid-range', 'central', 'affordable']:
        tier_data = df[df['tier'] == tier]
        
        if len(tier_data) == 0:
            continue
        
        avg_price = tier_data['price'].mean()
        neighborhoods_in_tier = tier_data['neighborhood'].unique()
        
        tier_stats.append({
            'tier': tier,
            'average_price': round(avg_price, 2),
            'neighborhoods': list(neighborhoods_in_tier),
            'num_neighborhoods': len(neighborhoods_in_tier),
        })
        
        print(f"\n🏘️  {tier.upper()}")
        print(f"   Average Price: GHS {avg_price:.2f}")
        print(f"   Neighborhoods: {', '.join(neighborhoods_in_tier)}")
        print(f"   Count: {len(neighborhoods_in_tier)}")
    
    # Calculate price differences
    premium_avg = df[df['tier'] == 'premium']['price'].mean()
    affordable_avg = df[df['tier'] == 'affordable']['price'].mean()
    difference_pct = ((premium_avg - affordable_avg) / affordable_avg * 100)
    
    print(f"\n💡 Key Insight:")
    print(f"   Premium areas are {difference_pct:.1f}% more expensive than affordable areas")
    
    return tier_stats

def analyze_seasonal_trends(df):
    """Analyze seasonal price variations"""
    print("\n" + "="*80)
    print("📅 SEASONAL TREND ANALYSIS")
    print("="*80)
    
    seasonal_data = []
    
    for month in range(1, 13):
        month_data = df[df['month'] == month]
        avg_price = month_data['price'].mean()
        month_name = month_data['month_name'].iloc[0] if len(month_data) > 0 else f"Month {month}"
        
        seasonal_data.append({
            'month': month,
            'month_name': month_name,
            'average_price': round(avg_price, 2),
        })
        
        print(f"   {month_name:12} - GHS {avg_price:8.2f}")
    
    # Find highest and lowest
    highest = max(seasonal_data, key=lambda x: x['average_price'])
    lowest = min(seasonal_data, key=lambda x: x['average_price'])
    
    print(f"\n💡 Seasonal Insights:")
    print(f"   Highest: {highest['month_name']} (GHS {highest['average_price']:.2f})")
    print(f"   Lowest: {lowest['month_name']} (GHS {lowest['average_price']:.2f})")
    
    return seasonal_data

def generate_recommendations(df):
    """Generate actionable recommendations"""
    print("\n" + "="*80)
    print("💡 STRATEGIC RECOMMENDATIONS")
    print("="*80)
    
    recommendations = []
    
    # Recommendation 1: Neighborhood choice
    affordable_neighborhoods = df[df['tier'] == 'affordable']['neighborhood'].unique()
    premium_neighborhoods = df[df['tier'] == 'premium']['neighborhood'].unique()
    
    affordable_avg = df[df['tier'] == 'affordable']['price'].mean()
    premium_avg = df[df['tier'] == 'premium']['price'].mean()
    savings_pct = ((premium_avg - affordable_avg) / premium_avg * 100)
    
    rec1 = {
        'title': 'Neighborhood Selection Strategy',
        'description': f'Choose affordable neighborhoods (Tema, Madina, Adenta) to save {savings_pct:.1f}% on costs',
        'impact': 'High',
    }
    recommendations.append(rec1)
    print(f"\n1️⃣  Neighborhood Selection Strategy")
    print(f"    → Choose affordable neighborhoods to save {savings_pct:.1f}% on costs")
    print(f"    → Affordable areas: {', '.join(affordable_neighborhoods)}")
    
    # Recommendation 2: Category focus
    food_category = df[df['category'] == 'Food']['price'].mean()
    housing_category = df[df['category'] == 'Housing']['price'].mean()
    
    rec2 = {
        'title': 'Budget Prioritization',
        'description': 'Housing is the largest expense. Consider shared accommodation or suburbs.',
        'impact': 'High',
    }
    recommendations.append(rec2)
    print(f"\n2️⃣  Budget Prioritization")
    print(f"    → Housing: GHS {housing_category:.2f} (largest expense)")
    print(f"    → Food: GHS {food_category:.2f}")
    print(f"    → Recommendation: Consider shared housing or suburban areas")
    
    # Recommendation 3: Seasonal planning
    q4_data = df[df['month'].isin([10, 11, 12])]['price'].mean()
    q2_data = df[df['month'].isin([4, 5, 6])]['price'].mean()
    seasonal_diff = ((q4_data - q2_data) / q2_data * 100)
    
    rec3 = {
        'title': 'Seasonal Budget Planning',
        'description': f'Q4 is {seasonal_diff:.1f}% more expensive. Plan accordingly.',
        'impact': 'Medium',
    }
    recommendations.append(rec3)
    print(f"\n3️⃣  Seasonal Budget Planning")
    print(f"    → Q4 (Oct-Dec) is {seasonal_diff:.1f}% more expensive than Q2")
    print(f"    → Plan extra budget for holiday season")
    
    # Recommendation 4: Cost optimization
    rec4 = {
        'title': 'Cost Optimization Tips',
        'description': 'Use public transport, shop at local markets, and negotiate rent.',
        'impact': 'Medium',
    }
    recommendations.append(rec4)
    print(f"\n4️⃣  Cost Optimization Tips")
    print(f"    → Use tro-tro (local transport) instead of taxis/Uber")
    print(f"    → Shop at local markets for food (cheaper than supermarkets)")
    print(f"    → Negotiate rent, especially in off-peak seasons")
    
    return recommendations

def save_analysis_report(neighborhood_stats, category_stats, affordability_data, tier_stats, seasonal_data, recommendations):
    """Save comprehensive analysis report"""
    report = {
        'analysis_date': datetime.now().isoformat(),
        'neighborhoods': neighborhood_stats,
        'categories': category_stats,
        'affordability': affordability_data,
        'tiers': tier_stats,
        'seasonal': seasonal_data,
        'recommendations': recommendations,
    }
    
    with open('analysis_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n✅ Analysis report saved to: analysis_report.json")

def main():
    print("\n" + "="*80)
    print("🇬🇭 GHANA COST OF LIVING - COMPREHENSIVE ANALYSIS")
    print("="*80)
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Load data
    df = load_data()
    print(f"\n📊 Dataset Summary:")
    print(f"   • Total Records: {len(df):,}")
    print(f"   • Neighborhoods: {df['neighborhood'].nunique()}")
    print(f"   • Categories: {df['category'].nunique()}")
    print(f"   • Date Range: {df['date'].min().strftime('%Y-%m-%d')} to {df['date'].max().strftime('%Y-%m-%d')}")
    
    # Run analyses
    neighborhood_stats = analyze_neighborhood_costs(df)
    category_stats = analyze_category_trends(df)
    affordability_data = analyze_affordability(df)
    tier_stats = analyze_tier_comparison(df)
    seasonal_data = analyze_seasonal_trends(df)
    recommendations = generate_recommendations(df)
    
    # Save report
    save_analysis_report(neighborhood_stats, category_stats, affordability_data, tier_stats, seasonal_data, recommendations)
    
    print("\n" + "="*80)
    print("✨ ANALYSIS COMPLETE!")
    print("="*80)
    print("\n📁 Generated Files:")
    print("   • analysis_report.json - Comprehensive analysis data")
    print("   • ghana_cost_of_living.csv - Raw dataset")
    print("   • summary_statistics.json - Statistical summary")
    print("   • monthly_budgets.json - Budget estimates")

if __name__ == '__main__':
    main()
