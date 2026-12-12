# DCF Valuation & Scenario Simulation Framework

[![DCF Valuation Model Pipeline CI](https://img.shields.io/badge/CI-passing-brightgreen.svg)](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline-/actions)
[![Python 3.10](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

A fundamental valuation and scenario-simulation framework in Python combining 3-statement cash flow projections, WACC estimation, and Monte Carlo sensitivity analysis (`core/dcf_engine.py`) for equity and credit research.

---

## Architecture & Methodology

* **3-Statement Projection Framework:** Models linked income statement, balance sheet, and cash flow schedules driven by operating assumptions and revenue growth cases.
* **WACC & Capital Structure Module:** Computes cost of equity via CAPM, after-tax cost of debt, and target capital structure weights to establish the discount rate.
* **Monte Carlo Sensitivity Analysis:** Runs multi-draw simulations across terminal growth rates, operating margins, and discount rates to evaluate intrinsic value ranges and downside distributions.

---

## Mathematical Specifications

### 1. CAPM Cost of Equity & WACC

$$R_e = R_f + \beta(R_m - R_f)$$

$$\text{WACC} = \left(\frac{E}{V} \cdot R_e\right) + \left(\frac{D}{V} \cdot R_d \cdot (1 - T_c)\right)$$

### 2. Stochastic Intrinsic Enterprise Value

$$\text{EV}^{(i)} = \sum_{t=1}^{5} \frac{\text{FCFF}_t^{(i)}}{(1 + \text{WACC}^{(i)})^t} + \frac{\text{FCFF}_5^{(i)}(1 + g)}{(\text{WACC}^{(i)} - g)(1 + \text{WACC}^{(i)})^5}$$

Where $(i)$ denotes the $i$-th Monte Carlo draw across revenue growth, margin, and discount-rate assumptions.

---

## Repository Structure

```text
DCF-Valuation-Model-Pipeline-/
├── .devcontainer/              # Devcontainer configuration for Codespaces
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions automated test workflow
├── core/
│   └── dcf_engine.py           # DCF valuation & Monte Carlo simulation module
├── tests/
│   └── test_dcf_engine.py      # Automated pytest suite
├── .gitignore
├── main.py                     # Main execution script
├── README.md                   # Research framework documentation
├── repo_auditor.py             # Static AST analysis governance tool
└── requirements.txt            # Python dependencies
