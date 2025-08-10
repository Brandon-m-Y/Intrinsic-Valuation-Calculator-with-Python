import yfinance as yf


class CAPM:
    def __init__(self, ticker):
        """
               Initialize the DividendGrowthRate class.

               Parameters:
               - ticker (str): Stock ticker symbol (e.g., 'AAPL')
               """
        self.ticker = yf.Ticker(ticker)  # yfinance Ticker object

        # Stock info
        info = self.ticker.info
        self.Current_Stock_Price = info.get('currentPrice')

        self.Market_Cap = info.get('marketCap')
        self.ROE = info.get('returnOnEquity')
        self.Beta = info.get('beta')
        self.Last_dividend = info.get('dividendRate')
        self.Hist_Mkt_Rtn = 0.11

        # Fetch 10-year Treasury yield for Risk free rate
        self. Rf_ticker = yf.Ticker("^TNX")
        self.rfr = self.Rf_ticker.info.get('regularMarketPrice')   # This gives the yield in % (e.g. 4.2)
        self.Risk_Free_Rate = self.rfr / 100 if self.rfr is not None else 0.04                  # Convert to decimal for CAPM

    def CAPM_Calc(self):
        """Calculate required return using CAPM formula"""
        if self.Risk_Free_Rate is None or self.Beta is None:
            raise ValueError("Missing risk-free rate or beta for calculation.")
        
        required_return = self.Risk_Free_Rate + self.Beta * (self.Hist_Mkt_Rtn - self.Risk_Free_Rate)
        
        # Ensure reasonable bounds (between 0.5% and 50%)
        if required_return < 0.005:
            required_return = 0.005
        elif required_return > 0.50:
            required_return = 0.50
            
        return required_return

    def debug_capm(self):
        """Debug method to show CAPM calculation inputs and result"""
        print(f"\n=== CAPM Debug Info ===")
        print(f"Risk-Free Rate: {self.Risk_Free_Rate:.4f} ({self.Risk_Free_Rate*100:.2f}%)")
        print(f"Beta: {self.Beta:.4f}")
        print(f"Market Return: {self.Hist_Mkt_Rtn:.4f} ({self.Hist_Mkt_Rtn*100:.2f}%)")
        
        # Calculate without bounds first
        raw_return = self.Risk_Free_Rate + self.Beta * (self.Hist_Mkt_Rtn - self.Risk_Free_Rate)
        final_return = self.CAPM_Calc()
        
        print(f"Raw CAPM Return: {raw_return:.4f} ({raw_return*100:.2f}%)")
        print(f"Final Required Return: {final_return:.4f} ({final_return*100:.2f}%)")
        print("=" * 30)


