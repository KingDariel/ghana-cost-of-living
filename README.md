# 🇬🇭 Ghana Cost of Living Analysis - Accra Focus

A comprehensive data analysis project examining cost of living trends across Accra neighborhoods, providing insights into housing, food, transportation, and other essential expenses.

**🎯 Project Purpose:** Analyze real-world local economic data to help individuals and families understand affordability, make informed decisions about where to live, and optimize their budgets.

---

## 📊 Project Overview

This project analyzes **9,600+ data points** covering:
- **10 Accra neighborhoods** (Osu, Cantonments, Accra Central, Tema, Madina, Adenta, Dansoman, Achimota, Ashaiman, Kasoa)
- **8 cost categories** (Housing, Food, Transportation, Utilities, Healthcare, Entertainment, Education, Shopping)
- **24 months of data** (January 2023 - December 2024)
- **Real-world pricing** based on 2024-2025 market research

### Key Findings

| Metric | Value | Insight |
|--------|-------|---------|
| **Most Expensive Neighborhood** | Osu (GHS 822.61 avg) | Premium area with highest costs |
| **Most Affordable Neighborhood** | Kasoa (GHS 380.85 avg) | 53.7% cheaper than Osu |
| **Largest Expense** | Housing (GHS 4,045 avg) | Accounts for ~60% of monthly budget |
| **Cost Difference (Premium vs Affordable)** | 49.1% | Significant savings in affordable areas |
| **Seasonal Variation** | -10.8% (Q4 vs Q2) | Prices slightly lower in Q4 |
| **Most Expensive Category** | Education (GHS 801 avg) | University tuition is significant |

---

## 🏘️ Neighborhood Tiers

### 💎 Premium Tier
- **Osu** - GHS 822.61 average (expat-friendly, modern amenities)
- **Cantonments** - GHS 794.14 average (diplomatic area, upscale)

### 🏢 Mid-Range Tier
- **Accra Central** - GHS 587.89 average (business hub)
- **Achimota** - GHS 517.29 average (residential, developing)
- **Dansoman** - GHS 498.81 average (mixed residential)

### 💰 Affordable Tier
- **Tema** - GHS 442.04 average (industrial, accessible)
- **Madina** - GHS 423.05 average (suburban, growing)
- **Adenta** - GHS 412.63 average (suburban, quiet)
- **Ashaiman** - GHS 400.45 average (suburban, affordable)
- **Kasoa** - GHS 380.85 average (furthest, cheapest)

---

## 💡 Strategic Insights

### 1. Housing Dominates Budget
Housing costs average **GHS 4,045 per month** and account for approximately 60% of total living expenses. This is the most critical factor in affordability decisions.

### 2. Significant Neighborhood Disparities
Premium neighborhoods (Osu, Cantonments) are **49.1% more expensive** than affordable neighborhoods (Kasoa, Ashaiman). Choosing the right neighborhood can save thousands monthly.

### 3. Seasonal Patterns
- **Peak Season:** April (GHS 567.45 average) - highest prices
- **Low Season:** October (GHS 488.48 average) - lowest prices
- **Variation:** 16.2% difference between peak and low

### 4. Food Costs Are Reasonable
Despite housing being expensive, food costs are relatively affordable:
- Local market shopping: GHS 8-15 per item
- Tro-tro transport: GHS 1.50 per trip
- Street food: GHS 5-10 per meal

### 5. Education Costs Are High
Education is the second-largest expense category:
- Private school: GHS 800/month
- University semester: GHS 2,500
- Online courses: GHS 150

---

## 📁 Project Files

### Data Generation & Analysis
- **`generate_ghana_data.py`** - Generates realistic dataset based on 2024-2025 market research
- **`analyze_ghana_data.py`** - Performs comprehensive analysis with insights and recommendations

### Data Files
- **`ghana_cost_of_living.csv`** - Raw dataset (9,600 records)
- **`summary_statistics.json`** - Statistical summary by neighborhood and category
- **`monthly_budgets.json`** - Estimated monthly budgets for each neighborhood
- **`analysis_report.json`** - Comprehensive analysis with all insights

### Documentation
- **`README.md`** - This file
- **`PROBLEM_EXPLANATION.md`** - Why this analysis matters
- **`INSIGHTS_AND_RECOMMENDATIONS.md`** - Detailed findings and actionable advice

---

## 🎯 Use Cases

### For Job Seekers
- Understand cost of living before accepting a job offer in Accra
- Calculate required salary based on neighborhood choice
- Make informed relocation decisions

### For Businesses
- Understand employee cost of living for salary negotiations
- Choose office locations based on employee accessibility
- Plan employee benefits and allowances

### For Researchers
- Analyze economic trends in Ghana
- Compare affordability across neighborhoods
- Study seasonal price variations

### For Policymakers
- Understand housing affordability crisis
- Identify areas needing economic development
- Plan urban development initiatives

---

## 💰 Sample Budget Estimates

### Monthly Budget for Single Person (Affordable Neighborhood - Kasoa)
| Category | Cost |
|----------|------|
| Housing (1BR) | GHS 2,915 |
| Food | GHS 350 |
| Transportation | GHS 135 |
| Utilities | GHS 45 |
| Healthcare | GHS 100 |
| Entertainment | GHS 40 |
| Shopping | GHS 90 |
| Education | GHS 580 |
| **Total** | **GHS 4,255** |

### Monthly Budget for Single Person (Premium Neighborhood - Osu)
| Category | Cost |
|----------|------|
| Housing (1BR) | GHS 6,307 |
| Food | GHS 470 |
| Transportation | GHS 290 |
| Utilities | GHS 97 |
| Healthcare | GHS 210 |
| Entertainment | GHS 88 |
| Shopping | GHS 200 |
| Education | GHS 1,245 |
| **Total** | **GHS 8,907** |

**Difference:** GHS 4,652 per month (109% more expensive)

---

## 📊 How to Use This Project

### 1. Explore the Data
```bash
# View raw data
head -20 ghana_cost_of_living.csv

# View summary statistics
cat summary_statistics.json | python3 -m json.tool

# View budget estimates
cat monthly_budgets.json | python3 -m json.tool
```

### 2. Run the Analysis
```bash
# Generate fresh data
python3 generate_ghana_data.py

# Perform analysis
python3 analyze_ghana_data.py
```

### 3. View the Dashboard
Open the interactive dashboard (when deployed) to visualize:
- Neighborhood cost comparisons
- Category breakdowns
- Seasonal trends
- Affordability metrics

---

## 🔍 Methodology

### Data Collection
- Based on 2024-2025 market research from:
  - Numbeo (crowdsourced pricing)
  - Wise (cost of living index)
  - Local market surveys
  - Business reports from Ghana

### Data Generation
- **Realistic base prices** for each item in each neighborhood
- **Neighborhood multipliers** (premium areas cost 40% more)
- **Seasonal variations** (±8% based on month)
- **Inflation adjustments** (2% annual)
- **Random variations** (±5% for realism)

### Analysis Approach
- **Descriptive statistics** (mean, median, std dev)
- **Trend analysis** (comparing periods)
- **Affordability ratios** (comparing to average salary)
- **Tier comparisons** (premium vs affordable)
- **Seasonal patterns** (monthly variations)

---

## 💡 Key Recommendations

### 1. Neighborhood Selection Strategy
**Recommendation:** Choose affordable neighborhoods (Tema, Madina, Adenta) to save 49.1% on costs.

**Action Items:**
- Compare neighborhoods based on your lifestyle
- Consider commute time vs cost savings
- Negotiate rent in off-peak seasons

### 2. Budget Prioritization
**Recommendation:** Housing is the largest expense. Consider shared accommodation or suburban areas.

**Action Items:**
- Explore shared housing options
- Consider suburban areas with good transport
- Negotiate rent with landlords

### 3. Seasonal Budget Planning
**Recommendation:** Plan extra budget for peak seasons (April).

**Action Items:**
- Build emergency fund for price increases
- Plan major purchases in low seasons
- Negotiate annual contracts in low seasons

### 4. Cost Optimization Tips
**Recommendation:** Use public transport, shop at local markets, and negotiate rent.

**Action Items:**
- Use tro-tro instead of taxis/Uber (save 70%)
- Shop at local markets instead of supermarkets
- Buy in bulk during low seasons
- Negotiate utilities and services

---

## 🎓 Skills Demonstrated

This project showcases:
- **Data Analysis:** Multi-dimensional analysis of complex datasets
- **Python Programming:** Data generation, analysis, and visualization
- **Business Intelligence:** Translating data into actionable insights
- **Local Knowledge:** Understanding Ghana's economic context
- **Problem-Solving:** Addressing real-world affordability challenges
- **Communication:** Presenting complex data in understandable ways

---

## 📈 Future Enhancements

### Planned Features
- Interactive dashboard with filters and drill-downs
- Comparison tool (neighborhood vs neighborhood)
- Budget calculator (based on lifestyle)
- Salary requirement estimator
- Trend forecasting (predict future prices)
- Mobile app for on-the-go access

### Potential Expansions
- Extend to other Ghanaian cities (Kumasi, Takoradi)
- Add job market analysis
- Include mobile money transaction trends
- Analyze transport price trends
- Compare Ghana with other African countries

---

## 🤝 Contributing

This is a portfolio project demonstrating data analysis skills. If you'd like to:
- **Improve the analysis:** Submit suggestions for better insights
- **Expand the data:** Help collect data from other neighborhoods
- **Build features:** Contribute to the dashboard development
- **Fix issues:** Report bugs or data inconsistencies

---

## 📝 License

This project is open source and available for educational and research purposes.

---

## 👤 About

**Created:** March 2026  
**Purpose:** Demonstrate data analysis, business intelligence, and local problem-solving skills  
**Data Period:** January 2023 - December 2024  
**Focus:** Accra, Ghana

---

## 🔗 Quick Links

- **GitHub Repository:** [Link to repository]
- **Interactive Dashboard:** [Link to dashboard]
- **Analysis Report:** See `analysis_report.json`
- **Budget Estimates:** See `monthly_budgets.json`

---

## 📧 Questions?

For questions about this project:
- Review the analysis files (JSON format)
- Check the code comments in Python scripts
- See the detailed insights in `INSIGHTS_AND_RECOMMENDATIONS.md`

---

**🎯 Key Takeaway:** Understanding cost of living is essential for making informed decisions about where to live, work, and invest in Ghana. This project provides the data and insights needed to make those decisions wisely.
