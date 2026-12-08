# MACROVERSE
### A Quantitative Macro Research, Regime Detection & Strategy Platform

MACROVERSE is a Python-based quantitative research project focused on understanding US macroeconomic conditions, analyzing financial market relationships, identifying economic regimes, and evaluating systematic investment strategies.

The project combines macroeconomics, statistical analysis, time-series modelling, and quantitative finance into a modular research platform.

## Objectives

- Collect and process historical US macroeconomic and financial market data.
- Identify economic regimes using statistical and machine learning techniques.
- Analyze relationships between macroeconomic indicators and financial assets.
- Develop forecasting models for economic and financial variables.
- Construct and evaluate systematic quantitative strategies.
- Study portfolio performance and risk under different economic conditions.

## Technology Stack

- **Language:** Python
- **Data Processing:** Pandas, NumPy
- **Data Sources:** FRED API, Yahoo Finance
- **Statistical Analysis:** SciPy, Statsmodels
- **Machine Learning:** Scikit-learn
- **Visualization:** Matplotlib, Plotly
- **Dashboard:** Streamlit
- **Testing:** Pytest

## Current Implementation

### Phase 1: Data Infrastructure & Feature Engineering

Implemented:

- FRED API integration for US macroeconomic indicators.
- Yahoo Finance integration for historical market prices.
- Data validation and quality checks.
- Modular data acquisition pipeline.
- CPI year-over-year inflation calculation.
- GDP growth calculations (YoY and annualized QoQ).
- Unemployment and interest rate changes.
- US Treasury 10Y–2Y yield curve spread.
- Daily simple and logarithmic asset returns.
- Rolling and annualized historical volatility.
- Cross-asset return dataset.
- Automated tests for data validation and feature calculations.

### Data Sources

**FRED:** Federal Reserve Economic Data  
https://fred.stlouisfed.org/

**Yahoo Finance:** Historical financial market data  
https://finance.yahoo.com/

### Initial Research Universe

Macroeconomic indicators:
- CPI
- Real GDP
- Unemployment Rate
- Federal Funds Rate
- 2-Year Treasury Yield
- 10-Year Treasury Yield
- Industrial Production

Financial instruments:
- SPY — US Equities
- TLT — Long-term US Treasury Bonds
- GLD — Gold
- USO — Oil exposure
- UUP — US Dollar exposure

## Project Structure

```text
MACROVERSE/
│
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── cache/
│
├── notebooks/
│
├── src/
│   └── macroverse/
│       ├── data/
│       ├── features/
│       ├── macro/
│       ├── research/
│       ├── models/
│       ├── portfolio/
│       └── backtesting/
│
├── scripts/
├── app/
├── tests/
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Setup and Execution

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
pip install -e .
```

4. Configure the FRED API key in `.env`:

```text
FRED_API_KEY=your_api_key
```

5. Collect raw data:

```bash
python -m scripts.run_data_pipeline
```

6. Generate research features:

```bash
python -m scripts.run_feature_engineering
```

7. Run automated tests:

```bash
pytest -v
```

## Research Roadmap

- [x] Phase 1: Data Infrastructure & Feature Engineering
- [ ] Phase 2: Macroeconomic Analysis & Regime Detection
- [ ] Phase 3: Cross-Asset Quantitative Research
- [ ] Phase 4: Statistical Forecasting & Regime Models
- [ ] Phase 5: Portfolio Construction & Strategy Backtesting
- [ ] Phase 6: Interactive Research Terminal

## Research Philosophy

The project emphasizes statistical validity, economic interpretation, reproducibility, and realistic evaluation.

Models and strategies will be assessed using appropriate validation techniques, historical data, risk metrics, and out-of-sample performance.

The objective is not simply to produce predictions, but to understand the economic relationships, assumptions, and limitations behind quantitative research.

---

**Project Status:** Phase 1 — Data Infrastructure & Feature Engineering
