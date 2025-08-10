# Initialize import packages
import yfinance as yf
from Calculate_Growth_Rate_g import DividendGrowthRate
from CAPM_model import CAPM

"""
################################
Steady Growth Dividend Paying Stock CGM
################################
"""


class CGMmodel:
    def __init__(self, ticker):
        self.ticker = ticker

        # Calculate growth rate from your growth rate class
        dg = DividendGrowthRate(ticker)
        self.g = dg.compute_g()

        # Get r from CAPM class
        capm = CAPM(ticker)
        self.required_return = capm.CAPM_Calc()
        
        # Debug: Show CAPM calculation details
        capm.debug_capm()

        # Fetch current price and last dividend
        self.current_price = None
        self.last_dividend = None
        self._fetch_stock_data()

    def _fetch_stock_data(self):
        """Fetch current price and last dividend from Yahoo Finance"""
        company = yf.Ticker(self.ticker)
        info = company.info
        self.current_price = info.get('currentPrice')
        self.last_dividend = info.get('dividendRate')

        if self.current_price is None:
            raise KeyError(f"Current price data is missing for {self.ticker}.")
        if self.last_dividend is None:
            raise KeyError(f"Dividend data is missing for {self.ticker}.")

    def D1(self):
        """Project next year's dividend"""
        return self.last_dividend * (1 + self.g)

    def calculate_implied_return(self):
        """Calculate r = (D1 / P0) + g"""
        return (self.D1() / self.current_price) + self.g

    def intrinsic_value(self):
        """Calculate P0 = D1 / (r - g)"""
        if self.required_return <= self.g:
            raise ValueError(f"Required return ({self.required_return:.4f}) must be greater than growth rate ({self.g:.4f}).")
        
        # Calculate D1
        d1 = self.D1()
        
        # Calculate denominator
        denominator = self.required_return - self.g
        
        # Calculate intrinsic value
        intrinsic_val = d1 / denominator
        
        # Validate result
        if intrinsic_val <= 0:
            raise ValueError(f"Calculated intrinsic value ({intrinsic_val:.2f}) is not positive. Check inputs.")
        if intrinsic_val > 10000:  # Unrealistically high
            raise ValueError(f"Calculated intrinsic value ({intrinsic_val:.2f}) seems unrealistically high. Check inputs.")
            
        return intrinsic_val

    def handle_high_growth(self):
        """Handle cases where growth rate is too high for CGM model"""
        print(f"\n⚠️  High Growth Rate Issue Detected")
        print(f"Growth Rate (g): {self.g:.4f} ({self.g*100:.2f}%)")
        print(f"Required Return (r): {self.required_return:.4f} ({self.required_return*100:.2f}%)")
        print(f"Difference (r-g): {self.required_return - self.g:.4f}")
        
        if self.required_return <= self.g:
            print("\n❌ CGM Model Invalid: Required return must exceed growth rate")
            print("Consider using alternative valuation methods:")
            print("1. Multi-stage DDM (high growth + stable growth)")
            print("2. P/E ratio analysis")
            print("3. Discounted cash flow (DCF)")
            
            # Try to suggest a reasonable growth rate
            suggested_g = min(self.required_return - 0.02, 0.15)  # 2% below required return, max 15%
            print(f"\n💡 Suggested growth rate: {suggested_g:.4f} ({suggested_g*100:.2f}%)")
            
            return False
        return True

    def debug_calculation(self):
        """Display all calculation inputs and intermediate values for debugging"""
        print(f"\n=== CGM Model Debug Info for {self.ticker} ===")
        print(f"Current Price: ${self.current_price:.2f}")
        print(f"Last Dividend: ${self.last_dividend:.4f}")
        print(f"Growth Rate (g): {self.g:.4f} ({self.g*100:.2f}%)")
        print(f"Required Return (r): {self.required_return:.4f} ({self.required_return*100:.2f}%)")
        print(f"Next Year Dividend (D1): ${self.D1():.4f}")
        print(f"Denominator (r-g): {self.required_return - self.g:.4f}")
        
        if self.required_return <= self.g:
            print("⚠️  WARNING: Required return <= Growth rate (model will fail)")
        else:
            intrinsic = self.intrinsic_value()
            print(f"Intrinsic Value: ${intrinsic:.2f}")
            print(f"Current vs Intrinsic: {((intrinsic/self.current_price - 1)*100):.1f}% difference")
        print("=" * 50)
