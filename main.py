from src.dcf_engine import DCFValuationEngine

def main():
    print("--> Initializing DCF & Monte Carlo Valuation Pipeline...")
    
    # Baseline Metrics (In Millions)
    engine = DCFValuationEngine(fcf_baseline=150.0, wacc=0.085, terminal_growth=0.025)
    
    base_val = engine.calculate_enterprise_value(growth_rate=0.07)
    print(f"Base Case Enterprise Value: ${base_val['Enterprise_Value']:,.2f}M")
    
    mc_results = engine.run_monte_carlo(mean_growth=0.07, std_growth=0.02, simulations=1000)
    print(f"Monte Carlo 50th Percentile EV: ${mc_results['Enterprise_Value'].median():,.2f}M")
    print(f"Monte Carlo 95th Percentile EV: ${mc_results['Enterprise_Value'].quantile(0.95):,.2f}M")

if __name__ == "__main__":
    main()
