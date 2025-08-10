# Intrinsic Valuation Calculator

A comprehensive Python application for calculating the intrinsic value of dividend-paying stocks using multiple valuation models. This tool automatically selects the most appropriate valuation method based on the stock's characteristics and provides detailed analysis with a user-friendly GUI.

## 🚀 Features

### **Dual Valuation Models**
- **Gordon Growth Model (CGM)**: For stocks with sustainable dividend growth
- **Multi-Stage Dividend Discount Model (DDM)**: For high-growth stocks where CGM fails

### **Automatic Model Selection**
- Intelligently detects when CGM model is invalid (r < g)
- Seamlessly switches to Multi-Stage DDM for high-growth stocks
- No more calculation errors for aggressive dividend growers

### **Comprehensive Analysis**
- **CAPM Required Return**: Calculated using market data and stock beta
- **Dividend Growth Rate**: Historical analysis over 5 years
- **Intrinsic Value**: Multiple calculation methods with sensitivity analysis
- **Valuation Summary**: Clear buy/sell/hold recommendations

### **User-Friendly Interface**
- **Tkinter GUI**: Modern, intuitive interface
- **Real-time Results**: Live calculation updates
- **Debug Information**: Detailed calculation breakdowns
- **Error Handling**: Graceful fallbacks and helpful error messages

## 📊 Supported Stock Types

| Stock Type | Model Used | Example |
|------------|-------------|---------|
| **Stable Growth** | CGM Model | JNJ, PG, KO |
| **High Growth** | Multi-Stage DDM | KR, HD, LOW |
| **No Dividends** | Error Message | TSLA, AMZN |

## 🛠️ Installation

### **Prerequisites**
- Python 3.7 or higher
- pip package manager

### **Setup**
1. **Clone or download** the project files
2. **Navigate** to the project directory:
   ```bash
   cd y-finance
   ```
3. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```
4. **Activate virtual environment**:
   - **Windows**: `venv\Scripts\activate`
   - **macOS/Linux**: `source venv/bin/activate`
5. **Install dependencies**:
   ```bash
   pip install yfinance pandas
   ```

## 🚀 Usage

### **GUI Application (Recommended)**
```bash
python main.py
```

1. **Enter ticker symbol** (e.g., "KR", "AAPL", "JNJ")
2. **Click "Calculate Intrinsic Value"**
3. **View results** and analysis

### **Command Line Testing**
```bash
# Test individual components
python -c "from CAPM_model import CAPM; print(CAPM('KR').CAPM_Calc())"
python -c "from CGM_model import CGMmodel; print(CGMmodel('KR').debug_calculation())"

# Test Multi-Stage DDM
python Multi_Stage_DDM.py
```

## 📁 Project Structure

```
y-finance/
├── main.py                          # Main GUI application
├── CAPM_model.py                   # Capital Asset Pricing Model
├── Calculate_Growth_Rate_g.py      # Dividend growth rate calculator
├── CGM_model.py                    # Gordon Growth Model
├── Multi_Stage_DDM.py             # Multi-Stage Dividend Discount Model
├── README.md                       # This file
└── venv/                          # Virtual environment
```

## 🔧 Technical Details

### **Valuation Models**

#### **1. Gordon Growth Model (CGM)**
```
P₀ = D₁ / (r - g)
```
- **P₀**: Intrinsic value
- **D₁**: Next year's dividend
- **r**: Required rate of return (from CAPM)
- **g**: Dividend growth rate

#### **2. Multi-Stage DDM**
- **Stage 1**: High growth period (5-10 years)
- **Stage 2**: Sustainable growth (2-4%) forever
- **Formula**: PV(Stage 1) + PV(Terminal Value)

#### **3. CAPM Required Return**
```
r = Rf + β × (Rm - Rf)
```
- **Rf**: Risk-free rate (10-year Treasury)
- **β**: Stock beta
- **Rm**: Market return (assumed 11%)

### **Data Sources**
- **Stock Data**: Yahoo Finance (yfinance)
- **Treasury Yields**: ^TNX ticker
- **Market Data**: Historical analysis

## 📈 Example Output

### **Kroger (KR) - High Growth Stock**
```
=== CAPM Debug Info ===
Risk-Free Rate: 0.0428 (4.29%)
Beta: 0.5800
Market Return: 0.1100 (11.00%)
Raw CAPM Return: 0.0818 (8.18%)

=== Stage 1: High Growth Period (5 years) ===
Year 1: $1.5440 → PV: $1.4272
Year 2: $1.8778 → PV: $1.6046
...
Stage 1 Total PV: $11.8434

=== Stage 2: Terminal Value (Sustainable Growth) ===
Terminal Value PV: $74.0274

=== Final Results ===
Total Intrinsic Value: $85.87
Current Price: $74.24
Upside Potential: 15.7%
📈 Stock appears UNDERVALUED
```

## ⚠️ Limitations & Considerations

### **Model Assumptions**
- **Constant Growth**: Assumes stable long-term growth rates
- **Market Efficiency**: CAPM assumes efficient markets
- **Dividend Sustainability**: Assumes dividends continue indefinitely

### **Data Quality**
- **Yahoo Finance**: Subject to API limitations and data delays
- **Historical Data**: Past performance doesn't guarantee future results
- **Market Conditions**: Models may not account for extreme market events

### **Risk Factors**
- **Interest Rate Risk**: Changes in Treasury yields affect valuations
- **Beta Stability**: Stock betas can change over time
- **Growth Sustainability**: High growth rates may not be maintainable

## 🔍 Troubleshooting

### **Common Issues**

#### **1. "No module named 'yfinance'"**
```bash
pip install yfinance
```

#### **2. "Required return must be greater than growth rate"**
- **Normal**: This triggers automatic switch to Multi-Stage DDM
- **If persistent**: Check if stock has extremely high growth rates

#### **3. "Unable to retrieve data"**
- **Check ticker symbol** spelling
- **Verify internet connection**
- **Try different ticker** (some stocks may have limited data)

### **Debug Information**
The application provides detailed debug output:
- CAPM calculation breakdown
- Growth rate analysis
- Model selection reasoning
- Calculation steps

## 📚 Further Reading

### **Valuation Theory**
- **Gordon Growth Model**: [Investopedia - DDM](https://www.investopedia.com/terms/d/ddm.asp)
- **CAPM**: [Investopedia - CAPM](https://www.investopedia.com/terms/c/capm.asp)
- **Multi-Stage DDM**: [CFI - DDM](https://corporatefinanceinstitute.com/resources/knowledge/valuation/dividend-discount-model/)

### **Financial Data**
- **Yahoo Finance**: [finance.yahoo.com](https://finance.yahoo.com)
- **Treasury Yields**: [treasury.gov](https://www.treasury.gov)

## 🤝 Contributing

### **Improvement Ideas**
- **Additional Models**: DCF, P/E analysis, asset-based valuation
- **Data Sources**: Multiple financial data providers
- **Export Features**: PDF reports, Excel spreadsheets
- **Portfolio Analysis**: Multiple stock comparison

### **Code Quality**
- **Error Handling**: Comprehensive exception management
- **Documentation**: Clear docstrings and comments
- **Testing**: Unit tests for all models
- **Performance**: Optimization for large datasets

## 📄 License

This project is provided as-is for educational and personal use. Please ensure compliance with Yahoo Finance's terms of service and applicable financial regulations.

## ⚠️ Disclaimer

**This tool is for educational purposes only and should not be considered as financial advice. Always consult with qualified financial professionals before making investment decisions. Past performance does not guarantee future results.**

---

**Happy Valuing! 📊💰**
