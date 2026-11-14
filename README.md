# DCF Valuation Model Pipeline

![CI Workflow](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline/actions/workflows/ci.yml/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Automated fundamental DCF valuation pipeline featuring dynamic 3-statement cash flow forecasting, WACC estimation, and Monte Carlo sensitivity matrices[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span).

## 🚀 Architecture & Methodology

* **3-Statement Projection Engine:** Forecasts income statements, balance sheets, and cash flow schedules based on historical driver assumptions and revenue growth trajectories[span_4](start_span)[span_4](end_span)[span_5](start_span)[span_5](end_span).
* **Automated WACC Calculation:** Computes cost of equity using CAPM, after-tax cost of debt, and optimal capital structure weightings[span_6](start_span)[span_6](end_span)[span_7](start_span)[span_7](end_span).
* **Monte Carlo Sensitivity Analysis:** Runs probabilistic simulations across terminal growth rates, operating margins, and discount factors to generate intrinsic valuation distributions[span_8](start_span)[span_8](end_span)[span_9](start_span)[span_9](end_span).

---

## 📊 Mathematical Specifications

### 1. CAPM Cost of Equity & WACC

$$R_e = R_f + \beta(R_m - R_f)$$

$$\text{WACC} = \left(\frac{E}{V} \cdot R_e\right) + \left(\frac{D}{V} \cdot R_d \cdot (1 - T_c)\right)$$

### 2. Stochastic Intrinsic Enterprise Value

$$\text{EV}^{(i)} = \sum_{t=1}^{T} \frac{\text{FCFF}_t^{(i)}}{(1 + \text{WACC})^t} + \frac{\text{FCFF}_5^{(i)}(1 + g)}{(\text{WACC} - g)(1 + \text{WACC})^5}$$

Where $(i)$ denotes the $i$-th Monte Carlo draw from parameterized probability distributions for revenue growth, margins, and discount rates[span_10](start_span)[span_10](end_span)[span_11](start_span)[span_11](end_span).

---

## 📁 Repository Structure

```text
DCF-Valuation-Model-Pipeline/
├── .devcontainer/     # Devcontainer configuration for Codespaces
├── .github/
│   └── workflows/
│       └── ci.yml     # GitHub Actions automated test workflow
├── core/
│   └── dcf_engine.py  # DCF valuation & Monte Carlo simulation modules
├── tests/
│   └── test_dcf_engine.py # Automated pytest suite
├── main.py            # Main execution pipeline script
├── repo_auditor.py    # Static AST analysis governance tool
├── requirements.txt   # Python dependencies
└── README.md          # System documentation
