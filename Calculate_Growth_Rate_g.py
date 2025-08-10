import yfinance as yf
import pandas as pd


class DividendGrowthRate:
    def __init__(self, ticker):
        """
        Initialize the DividendGrowthRate class.

        Parameters:
        - ticker (str): Stock ticker symbol (e.g., 'AAPL')
        """
        self.ticker = yf.Ticker(ticker)      # yfinance Ticker object
        self.g = None                         # Dividend growth rate (average YoY % change)
        self.yoy_change = None                # Series of YoY % changes

    def compute_g(self):
        """
        Calculate the average year-over-year (YoY) percentage change
        in dividends over the last 5 years, and store as `g`.

        Returns:
        - g (float): Average YoY dividend growth rate
        """
        dividends = self.ticker.dividends     # Get dividend history as Series

        if dividends.empty:
            # If no dividends available, set growth to 0 and exit
            self.g = 0
            self.yoy_change = pd.Series(dtype=float)
            return self.g

        # Standardize datetime index and drop timezone info
        dividends.index = pd.to_datetime(dividends.index).tz_localize(None)

        # Compute cutoff date 5 years ago from today
        cutoff_date = pd.Timestamp.today() - pd.DateOffset(years=5)

        # Filter for dividends within the last 5 years
        dividends_5yr = dividends[dividends.index >= cutoff_date]

        if dividends_5yr.empty:
            # If no dividend data in last 5 years, return 0
            self.g = 0
            self.yoy_change = pd.Series(dtype=float)
            return self.g

        # Resample by year-end and compute mean dividend per year
        avg_per_year = dividends_5yr.resample("YE").mean()

        # Compute year-over-year percent change and fill NaN (first year) with 0
        percent_change = avg_per_year.pct_change().fillna(0)

        # Store YoY series and compute average growth rate
        self.yoy_change = percent_change
        self.g = percent_change.mean()

        # Validate growth rate is reasonable (between -50% and +100%)
        if self.g < -0.50:
            self.g = -0.50
        elif self.g > 1.00:
            self.g = 1.00

        # Additional validation: growth rate shouldn't exceed sustainable levels
        # Most companies can't sustain >15% dividend growth indefinitely
        if self.g > 0.15:
            print(f"⚠️  Warning: High growth rate ({self.g*100:.1f}%) detected.")
            print("   This may not be sustainable long-term.")
            print("   Consider using a multi-stage DDM model instead.")
            
        return self.g

    def get_yoy_series(self):
        """
        Return the full year-over-year (YoY) percentage change series.

        Returns:
        - pd.Series: YoY % change values by year
        """
        if self.yoy_change is None:
            # Compute if not already done
            self.compute_g()
        return self.yoy_change








# # Initialize ticker symbol
#
# ticker = yf.Ticker("AAPL")
# dividends = ticker.dividends
#
#
# # Ensure datetime index
# dividends.index = pd.to_datetime(dividends.index)
#
#
# # Define 5-year cutoff date
# cutoff_date = pd.Timestamp.today() - pd.DateOffset(years=5)
#
#
# # Convert index to timezone-naive datetime
# dividends.index = dividends.index.tz_localize(None)
#
#
# # Filter last 5 years
# dividends_5yr = dividends[dividends.index >= cutoff_date]
#
#
# # Average dividend per year (mean of individual payouts)
# avg_per_year = dividends_5yr.resample("YE").mean()
#
#
# # Compute year-over-year percent change
# percent_change = avg_per_year.pct_change()
#
#
# # Combine for clarity and fill na
# df = pd.DataFrame({
#     'Total Dividends': percent_change,
#     'YoY % Change': percent_change
# })
#
# df['YoY % Change'] = df['YoY % Change'].fillna(0)
#
#
# # Compute average YoY % Change as g
# g = df["YoY % Change"].mean()
#
#
# print(f"Estimated dividend growth rate (g): {g:.4f}")


