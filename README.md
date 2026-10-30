# DCF-Valuation-Model-Pipeline

[![CI Pipeline](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline/actions/workflows/ci.yml)

![Python 3.10](https://img.shields.io/badge/python-3.10-blue.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Automated fundamental DCF valuation pipeline featuring dynamic 3-statement cash flow forecasting, WACC estimation, and Monte Carlo sensitivity matrices.

## 📌 Architecture & Methodology

* **3-Statement Projection Engine:** Forecasts income statements, balance sheets, and cash flow schedules based on historical driver assumptions and revenue growth trajectories.
* **Automated WACC Calculation:** Computes cost of equity using CAPM, cost of debt, and optimal capital structure weighting.
* **Monte Carlo Sensitivity Analysis:** Runs probabilistic simulations on terminal growth rates and discount factors to generate valuation distributions.

## 🚀 Quickstart

```bash
git clone [https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline.git](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline.git)
cd DCF-Valuation-Model-Pipeline
python src/dcf_pipeline.py
