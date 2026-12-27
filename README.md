# Mutual_Fund_Analytics-Task5- 
# Advanced Analytics - Mutual Fund Analytics

## Overview
This project performs advanced risk and investor behaviour
analysis on 40 mutual fund schemes using NAV history,
investor transactions, fund master and portfolio holdings data.

## Dataset
- fund_master.csv - 40 schemes, category and sub-category
- nav_history.csv - 46,000 daily NAV records
- investor_transactions.csv - 32,778 transactions
- portfolio_holdings.csv - sector-wise holdings

## Analysis Performed
1. Historical VaR (95%) and CVaR for all 40 schemes
2. Rolling 90-day Sharpe ratio for 5 key equity funds
3. Investor cohort analysis by first transaction year
4. SIP continuity analysis (avg gap > 35 days = at-risk)
5. Fund recommender based on risk appetite
6. Sector concentration using HHI = sum of squared weights

## Files
- Advanced_Analytics.ipynb - main analysis notebook
- var_cvar_report.csv - VaR and CVaR report
- recommender.py - fund recommendation script
- rolling_sharpe_chart.png - rolling Sharpe chart

## How to Run
1. Install pandas, numpy and matplotlib
2. Keep all CSV files in the same folder
3. Open Advanced_Analytics.ipynb and run all cells
4. For recommender, run: python recommender.py
5. Enter risk appetite: low / moderate / high

## Key Insights
- Equity funds have higher downside risk than debt funds
- Sharpe ratio changes over time, it is not constant
- Investors with SIP gap above 35 days are at-risk
- High HHI funds are concentrated in few sectors

## Tools Used
Python, Pandas, NumPy, Matplotlib

## Author
Phanindra Reddy
Data Analyst Intern, Bluestock Fintech
