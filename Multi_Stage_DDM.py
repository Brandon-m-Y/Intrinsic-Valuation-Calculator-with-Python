import yfinance as yf
import pandas as pd
from CAPM_model import CAPM
from Calculate_Growth_Rate_g import DividendGrowthRate


class MultiStageDDM:
    """
    Multi-Stage Dividend Discount Model for stocks with high growth rates
    that exceed their required return (making CGM invalid).
    """
    
    def __init__(self, ticker):
        self.ticker = ticker
        
        # Get CAPM required return
        capm = CAPM(ticker)
        self.required_return = capm.CAPM_Calc()
        
        # Get current growth rate
        dg = DividendGrowthRate(ticker)
        self.current_growth = dg.compute_g()
        
        # Fetch stock data
        self._fetch_stock_data()
        
    def _fetch_stock_data(self):
        """Fetch current price and dividend data"""
        company = yf.Ticker(self.ticker)
        info = company.info
        self.current_price = info.get('currentPrice')
        self.last_dividend = info.get('dividendRate')
        
        if self.current_price is None:
            raise KeyError(f"Current price data missing for {self.ticker}")
        if self.last_dividend is None:
            raise KeyError(f"Dividend data missing for {self.ticker}")
    
    def calculate_intrinsic_value(self, high_growth_years=5, sustainable_growth=0.03):
        """
        Calculate intrinsic value using two-stage DDM
        
        Parameters:
        - high_growth_years: Number of years for high growth stage
        - sustainable_growth: Long-term sustainable growth rate (usually 2-4%)
        """
        
        if self.required_return <= sustainable_growth:
            raise ValueError(f"Required return ({self.required_return:.4f}) must exceed sustainable growth ({sustainable_growth:.4f})")
        
        # Stage 1: High growth dividends
        stage1_value = 0
        current_dividend = self.last_dividend
        
        print(f"\n=== Stage 1: High Growth Period ({high_growth_years} years) ===")
        print(f"Starting dividend: ${current_dividend:.4f}")
        print(f"Growth rate: {self.current_growth:.4f} ({self.current_growth*100:.2f}%)")
        print(f"Discount rate: {self.required_return:.4f} ({self.required_return*100:.2f}%)")
        print("-" * 50)
        
        for year in range(1, high_growth_years + 1):
            # Project dividend for this year
            projected_dividend = current_dividend * (1 + self.current_growth) ** year
            
            # Discount to present value
            discounted_value = projected_dividend / ((1 + self.required_return) ** year)
            stage1_value += discounted_value
            
            print(f"Year {year}: ${projected_dividend:.4f} → PV: ${discounted_value:.4f}")
            current_dividend = projected_dividend
        
        print(f"Stage 1 Total PV: ${stage1_value:.4f}")
        
        # Stage 2: Terminal value with sustainable growth
        print(f"\n=== Stage 2: Terminal Value (Sustainable Growth) ===")
        print(f"Final dividend from Stage 1: ${current_dividend:.4f}")
        print(f"Sustainable growth rate: {sustainable_growth:.4f} ({sustainable_growth*100:.2f}%)")
        
        # Terminal value formula: P = D * (1+g) / (r-g)
        terminal_dividend = current_dividend * (1 + sustainable_growth)
        terminal_value = terminal_dividend / (self.required_return - sustainable_growth)
        
        # Discount terminal value to present
        terminal_pv = terminal_value / ((1 + self.required_return) ** high_growth_years)
        
        print(f"Terminal dividend: ${terminal_dividend:.4f}")
        print(f"Terminal value: ${terminal_value:.4f}")
        print(f"Terminal value (PV): ${terminal_pv:.4f}")
        
        # Total intrinsic value
        intrinsic_value = stage1_value + terminal_pv
        
        print(f"\n=== Final Results ===")
        print(f"Stage 1 PV: ${stage1_value:.4f}")
        print(f"Terminal Value PV: ${terminal_pv:.4f}")
        print(f"Total Intrinsic Value: ${intrinsic_value:.4f}")
        print(f"Current Price: ${self.current_price:.4f}")
        
        return intrinsic_value
    
    def analyze_valuation(self, high_growth_years=5, sustainable_growth=0.03):
        """Complete valuation analysis with recommendations"""
        try:
            intrinsic_value = self.calculate_intrinsic_value(high_growth_years, sustainable_growth)
            
            # Calculate metrics
            diff = intrinsic_value - self.current_price
            upside = (intrinsic_value / self.current_price - 1) * 100
            
            print(f"\n=== Valuation Summary ===")
            print(f"Intrinsic Value: ${intrinsic_value:.2f}")
            print(f"Current Price: ${self.current_price:.2f}")
            print(f"Difference: ${diff:.2f}")
            print(f"Upside Potential: {upside:.1f}%")
            
            if diff > 0:
                print("📈 Stock appears UNDERVALUED")
            elif diff < 0:
                print("📉 Stock appears OVERVALUED")
            else:
                print("⚖️  Stock appears FAIRLY VALUED")
                
            # Sensitivity analysis
            print(f"\n=== Sensitivity Analysis ===")
            print("Varying sustainable growth rate (g):")
            for g in [0.02, 0.025, 0.03, 0.035, 0.04]:
                if self.required_return > g:
                    try:
                        val = self.calculate_intrinsic_value(high_growth_years, g)
                        print(f"g = {g*100:.1f}%: ${val:.2f}")
                    except:
                        print(f"g = {g*100:.1f}%: Invalid")
                        
        except Exception as e:
            print(f"Error in valuation: {e}")


def main():
    """Test the multi-stage DDM with Kroger"""
    ticker = "KR"
    print(f"Testing Multi-Stage DDM for {ticker}")
    print("=" * 60)
    
    try:
        model = MultiStageDDM(ticker)
        model.analyze_valuation(high_growth_years=5, sustainable_growth=0.025)
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
