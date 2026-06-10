# Historical Value at Risk (VaR) of a Zero-Coupon Bond

This project implements a Historical Value at Risk (VaR) model for a zero-coupon bond using historical yield shocks from the US 10-Year Treasury Yield (^TNX).

## Overview

The objective is to estimate the potential loss of a fixed-income position under adverse market movements by applying a Historical Simulation approach.

The model:

1. Imports historical yield data.
2. Computes 10-day yield shocks.
3. Builds a zero-coupon bond using QuantLib.
4. Revalues the bond under each historical scenario.
5. Generates the Profit and Loss (P&L) distribution.
6. Calculates the 95% Historical VaR.

## Methodology

Let:

- \( r_0 \) be the current yield.
- \( s_i \) be the historical 10-day yield shocks.

The shocked scenarios are computed as:

\[
r_i = r_0 + s_i
\]

For each scenario, the bond is repriced and the corresponding P&L is obtained:

\[
PnL_i = B(r_i) - B(r_0)
\]

The Historical VaR at confidence level \( \alpha \) is estimated as the empirical quantile of the P&L distribution.

## Model Assumptions

- Historical Simulation approach.
- 10-day holding period.
- Confidence level: 95%.
- Flat yield curve.
- Zero-coupon bond with 1-year maturity.
- Nominal value: 100.

## Technologies

- Python
- QuantLib
- NumPy
- Pandas
- Matplotlib

## Project Structure

```
├── var_historical.py
├── datos.csv
├── README.md
└── requirements.txt
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Running the Project

```bash
python var_historical.py
```

The script outputs:

- Current bond price.
- Historical VaR estimate.
- Histogram of the P&L distribution.
- VaR visualization.

## Possible Improvements

- Parametric VaR.
- Monte Carlo VaR.
- Multi-factor yield curve shocks.
- Backtesting framework.
- Expected Shortfall (CVaR).
- Interest rate models such as Vasicek or Hull-White.

## Author

Guillermo Tabera

Mathematics Graduate interested in Quantitative Finance, Risk Management and Financial Analytics.