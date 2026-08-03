# Quantitative Research on Indian Equities

A quantitative research project exploring statistical arbitrage, factor investing, stochastic processes, and systematic trading strategies using the top 10 stocks of the NIFTY 50.

This repository documents the complete research process, beginning with raw market data collection and progressing through feature engineering, statistical validation, backtesting, multi-factor modeling, and stochastic calculus.

---

## Project Objectives

The goal of this project is to understand how quantitative trading strategies are researched, tested, and evaluated rather than simply implementing trading indicators.

The project focuses on:

- Historical market data analysis
- Return and volatility modeling
- Statistical properties of financial markets
- Mean reversion and momentum factors
- Multi-factor models
- Robust backtesting
- Stochastic process modeling
- Mathematical finance foundations

---

# Repository Structure

```
QUANT_RESEARCH/
│
├── .venv/                     # Virtual environment
├── data/
│   ├── combined_stock_data.csv
│   ├── multi_stock_df.csv
│   ├── performance.csv
│   └── strategy_df.csv
│
├── notebooks/
│   ├── 01_Foundations_Data_Collection.ipynb
│   ├── 02_Foundations_Returns.ipynb
│   ├── 03_Foundations_EDA.ipynb
│   ├── 04_Foundations_Risk.ipynb
│   ├── 05_Strategy_Mean_Reversion.ipynb
│   ├── 06_Strategy_Backtesting.ipynb
│   ├── 07_Strategy_Performance.ipynb
│   ├── 08_Research_Statistics.ipynb
│   ├── 09_Research_Multi_Factor.ipynb
│   ├── 10_Research_Production_Backtest.ipynb
│   ├── 11_Math_Brownian_Motion.ipynb
│   └── 12_Math_Ornstein_Uhlenbeck.ipynb
│
├── .gitignore
├── .python-version
├── main.ipynb
├── main.py
├── pyproject.toml
├── quant_utils.py
├── README.md
└── uv.lock
```

---

# Research Workflow

```
Market Data
      │
      ▼
Data Cleaning
      │
      ▼
Return Calculation
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Risk Analysis
      │
      ▼
Correlation Analysis
      │
      ▼
Factor Construction
      │
      ▼
Mean Reversion
      │
      ▼
Momentum
      │
      ▼
Cross-sectional Normalization
      │
      ▼
OLS Regression
      │
      ▼
Multi-Factor Model
      │
      ▼
Backtesting
      │
      ▼
Performance Evaluation
      │
      ▼
Statistical Validation
      │
      ▼
Production-Credible Backtesting
      │
      ▼
Brownian Motion
      │
      ▼
Geometric Brownian Motion
      │
      ▼
Ornstein-Uhlenbeck Process
```

---

# Topics Covered

## Data Collection

- Downloading OHLCV data
- Data cleaning
- Missing value handling
- Time series preprocessing

---

## Return Analysis

- Simple Returns
- Log Returns
- Annualized Returns
- Return Visualization

---

## Exploratory Data Analysis

- Histograms
- Distribution Analysis
- Fat Tails
- QQ Plots
- Skewness
- Kurtosis

---

## Risk Analysis

- Rolling Volatility
- Annualized Volatility
- Covariance
- Correlation Matrix
- Heatmaps

---

## Factor Research

### Mean Reversion

- Rolling Mean
- Rolling Standard Deviation
- Z-score
- Trading Signals

### Momentum

- Rolling Returns
- Momentum Factor

### Cross-Sectional Normalization

- Z-score normalization
- Comparable factor scaling

---

## Multi-Factor Model

- Linear Combination of Factors
- Ordinary Least Squares (OLS)
- Matrix Algebra
- Regression Coefficients
- Feature Combination

---

## Strategy Backtesting

- Signal Generation
- Position Management
- Strategy Returns
- Buy-and-Hold Benchmark
- Equity Curve

---

## Performance Evaluation

- Sharpe Ratio
- Annualized Return
- Maximum Drawdown
- Win Rate
- Average Win
- Average Loss

---

## Statistical Validation

- Hypothesis Testing
- t-Test
- p-value
- Confidence Intervals
- Statistical Significance

---

## Production-Credible Backtesting

- Transaction Costs
- Slippage
- Walk-Forward Validation
- Out-of-Sample Testing
- Monte Carlo Simulation

---

## Mathematical Finance

### Random Walk

- Random Variables
- Central Limit Theorem
- Brownian Motion

### Geometric Brownian Motion

- GBM Simulation
- Historical vs Simulated Prices
- Log Price Dynamics
- Volatility Drag

### Ornstein-Uhlenbeck Process

- Mean-Reverting Processes
- Parameter Estimation
- Half-Life Calculation
- Pairs Trading

---

# Mathematical Concepts

This project applies concepts from:

- Probability Theory
- Statistics
- Linear Algebra
- Regression Analysis
- Time Series Analysis
- Stochastic Processes
- Stochastic Calculus
- Mathematical Finance

---

# Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Scikit-learn
- yfinance

---

# Results

The project evaluates trading strategies using:

- Annualized Return
- Annualized Volatility
- Sharpe Ratio
- Maximum Drawdown
- Win Rate
- Strategy Equity Curve
- Statistical Significance
- Out-of-Sample Performance

---

# Future Work

Planned extensions include:

- Principal Component Analysis (PCA)
- Portfolio Optimization
- Cointegration Testing
- Kalman Filters
- Hidden Markov Models
- GARCH Volatility Models
- Black-Scholes Option Pricing
- Monte Carlo Option Pricing
- Value at Risk (VaR)
- Risk Parity Portfolios
- Machine Learning Alpha Models
- Reinforcement Learning for Trading

---

# References

- John C. Hull – *Options, Futures, and Other Derivatives*
- Sheldon Ross – *Introduction to Probability Models*
- Steven Shreve – *Stochastic Calculus for Finance I*
- Marcos López de Prado – *Advances in Financial Machine Learning*
- Ernest Chan – *Algorithmic Trading*
- Ernest Chan – *Quantitative Trading*
- MIT OCW 18.05 – Introduction to Probability and Statistics
- MIT OCW 18.06 – Linear Algebra
- 3Blue1Brown – *Essence of Linear Algebra*

---

# Disclaimer

This project is intended solely for educational and research purposes. It does not constitute financial or investment advice. Historical performance does not guarantee future results.