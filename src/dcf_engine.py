import numpy as np
import pandas as pd

class DCFValuationEngine:
    def __init__(self, fcf_baseline: float, wacc: float, terminal_growth: float, projection_years: int = 5):
        self.fcf_baseline = fcf_baseline
        self.wacc = wacc
        self.terminal_growth = terminal_growth
        self.projection_years = projection_years

    def calculate_enterprise_value(self, growth_rate: float) -> dict:
        forecasted_fcfs = []
        discount_factors = []
        
        for yr in range(1, self.projection_years + 1):
            fcf = self.fcf_baseline * ((1 + growth_rate) ** yr)
            discount = (1 + self.wacc) ** yr
            forecasted_fcfs.append(fcf / discount)
            
        pv_explicit_fcfs = sum(forecasted_fcfs)
        
        # Terminal Value via Perpetuity Growth Model
        terminal_fcf = self.fcf_baseline * ((1 + growth_rate) ** self.projection_years) * (1 + self.terminal_growth)
        terminal_value = terminal_fcf / (self.wacc - self.terminal_growth)
        pv_terminal_value = terminal_value / ((1 + self.wacc) ** self.projection_years)
        
        enterprise_value = pv_explicit_fcfs + pv_terminal_value
        
        return {
            "Enterprise_Value": enterprise_value,
            "PV_Explicit_FCF": pv_explicit_fcfs,
            "PV_Terminal_Value": pv_terminal_value
        }

    def run_monte_carlo(self, mean_growth: float, std_growth: float, simulations: int = 1000) -> pd.DataFrame:
        results = []
        np.random.seed(42)
        growth_sims = np.random.normal(mean_growth, std_growth, simulations)
        
        for g in growth_sims:
            val = self.calculate_enterprise_value(g)["Enterprise_Value"]
            results.append({"Simulated_Growth": g, "Enterprise_Value": val})
            
        return pd.DataFrame(results)
