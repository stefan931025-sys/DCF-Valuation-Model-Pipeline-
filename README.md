# DCF Valuation Model Pipeline

[![CI Pipeline](https://img.shields.io/badge/build-passing-brightgreen)](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline-)
[![Python Version](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Automated fundamental DCF valuation pipeline featuring dynamic 3-statement cash flow forecasting, WACC estimation, and Monte Carlo sensitivity matrices[span_6](start_span)[span_6](end_span).

---

## Architecture & Methodology

* **3-Statement Projection Engine:** Forecasts income statements, balance sheets, and cash flow schedules based on historical driver assumptions and revenue growth trajectories[span_7](start_span)[span_7](end_span).
* **Automated WACC Calculation:** Computes cost of equity using CAPM, after-tax cost of debt, and optimal capital structure weighting[span_8](start_span)[span_8](end_span).
* **Monte Carlo Sensitivity Analysis:** Runs probabilistic simulations across terminal growth rates, operating margins, and discount factors to generate intrinsic valuation distributions[span_9](start_span)[span_9](end_span).

---

## Mathematical Specifications

### 1. CAPM Cost of Equity & WACC
$$R_e = R_f + \beta (R_m - R_f)$$
$$\text{WACC} = \left(\frac{E}{V} \cdot R_e\right) + \left(\frac{D}{V} \cdot R_d \cdot (1 - T_c)\right)$$

### 2. Stochastic Intrinsic Enterprise Value
$$\text{EV}^{(i)} = \sum_{t=1}^{T} \frac{\text{FCFF}_t^{(i)}}{(1 + \text{WACC}^{(i)})^t} + \frac{\text{FCFF}_T^{(i)} (1 + g^{(i)})}{(\text{WACC}^{(i)} - g^{(i)})(1 + \text{WACC}^{(i)})^T}$$
Where $(i)$ denotes the $i\text{-th}$ Monte Carlo draw from parameterized probability distributions for revenue growth, margins, and discount rates.

---

## System Architecture & Data Flow

```text
+-----------------------------------------------------------------------------------+
|                   HISTORICAL FINANCIALS & STOCHASTIC PARAMETERS                   |
|        (Driver Assumptions, Beta, Risk-Free Rate, & Distribution Bounds)          |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                       3-STATEMENT & MONTE CARLO DCF ENGINE                        |
|  * Integrated Income/Balance/CF Schedules     * Dynamic CAPM & WACC Estimator     |
|  * Vectorized Monte Carlo Path Generator      * Gordon Growth Terminal Solver     |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                     VALUATION DISTRIBUTIONS & SENSITIVITY GRIDS                   |
|       (Implied Share Price Percentiles, Confidence Intervals, & Matrices)         |
+-----------------------------------------------------------------------------------+
