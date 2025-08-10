
from CGM_model import CGMmodel

ticker = "KR"
try:
    model = CGMmodel(ticker)
    intrinsic_value = model.intrinsic_value()
    current_price = model.current_price
    diff = intrinsic_value - current_price
    print(f"Intrinsic Value is: ${intrinsic_value:.2f}")
    print(f"Current Price is: ${current_price:.2f}")
    print(f"Intrinsic - Current Value is: ${diff:.2f}")
except ValueError as e:
    print(f"Error calculating intrinsic value: {e}")
except KeyError:
    print("Unable to retrieve full dividend or price data for this ticker.")
