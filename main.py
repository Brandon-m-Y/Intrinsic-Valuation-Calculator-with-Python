from CGM_model import CGMmodel
from Multi_Stage_DDM import MultiStageDDM
import tkinter as tk
from tkinter import ttk, messagebox
import sys


class DividendValuationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Dividend Valuation Calculator")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main title
        title_label = tk.Label(
            self.root, 
            text="Intrinsic Valuation Calculator", 
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg='#f0f0f0')
        input_frame.pack(pady=20)
        
        # Ticker input
        tk.Label(
            input_frame, 
            text="Enter Ticker Symbol:", 
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        ).pack()
        
        self.ticker_entry = tk.Entry(
            input_frame, 
            font=("Arial", 14),
            width=15,
            justify='center'
        )
        self.ticker_entry.pack(pady=10)
        self.ticker_entry.insert(0, "AAPL")
        self.ticker_entry.bind('<Return>', lambda e: self.calculate_value())
        
        # Calculate button
        self.calc_button = tk.Button(
            input_frame,
            text="Calculate Intrinsic Value",
            command=self.calculate_value,
            font=("Arial", 12, "bold"),
            bg='#3498db',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.calc_button.pack(pady=20)
        
        # Results frame
        self.results_frame = tk.Frame(self.root, bg='white', relief='raised', bd=2)
        self.results_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Results title
        self.results_title = tk.Label(
            self.results_frame,
            text="Results will appear here",
            font=("Arial", 16, "bold"),
            bg='white',
            fg='#7f8c8d'
        )
        self.results_title.pack(pady=20)
        
        # Text widget for detailed results
        self.results_text = tk.Text(
            self.results_frame,
            height=20,
            width=80,
            font=("Consolas", 10),
            bg='#f8f9fa',
            fg='#2c3e50',
            wrap='word',
            state='disabled'
        )
        self.results_text.pack(pady=10, padx=20, fill='both', expand=True)
        
        # Scrollbar for results
        scrollbar = ttk.Scrollbar(self.results_frame, orient='vertical', command=self.results_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
    def calculate_value(self):
        ticker = self.ticker_entry.get().strip().upper()
        if not ticker:
            messagebox.showerror("Error", "Please enter a ticker symbol")
            return
            
        # Clear previous results
        self.results_text.config(state='normal')
        self.results_text.delete(1.0, tk.END)
        self.results_title.config(text=f"Results for {ticker}")
        
        try:
            # Disable button during calculation
            self.calc_button.config(state='disabled', text="Calculating...")
            self.root.update()
            
            # Try CGM model first
            try:
                model = CGMmodel(ticker)
                
                # Capture debug output
                import io
                import sys
                
                # Redirect stdout to capture debug output
                old_stdout = sys.stdout
                new_stdout = io.StringIO()
                sys.stdout = new_stdout
                
                try:
                    # Run debug methods
                    model.debug_calculation()
                    
                    # Check if we can use the CGM model
                    if not model.handle_high_growth():
                        # CGM model failed, switch to Multi-Stage DDM
                        sys.stdout = old_stdout
                        self.results_text.insert(tk.END, "⚠️  CGM Model Failed: Required return < Growth rate\n")
                        self.results_text.insert(tk.END, "🔄 Switching to Multi-Stage DDM Model...\n\n")
                        
                        # Use Multi-Stage DDM
                        self._use_multi_stage_ddm(ticker)
                        return
                    
                    # Calculate intrinsic value with CGM
                    intrinsic_value = model.intrinsic_value()
                    current_price = model.current_price
                    diff = intrinsic_value - current_price
                    
                    # Get captured output
                    debug_output = new_stdout.getvalue()
                    sys.stdout = old_stdout
                    
                    # Display CGM results
                    self.results_text.insert(tk.END, debug_output)
                    self.results_text.insert(tk.END, "\n" + "="*60 + "\n")
                    self.results_text.insert(tk.END, "FINAL RESULTS (CGM Model):\n")
                    self.results_text.insert(tk.END, f"Intrinsic Value: ${intrinsic_value:.2f}\n")
                    self.results_text.insert(tk.END, f"Current Price: ${current_price:.2f}\n")
                    self.results_text.insert(tk.END, f"Difference: ${diff:.2f}\n")
                    
                    # Color code the difference
                    if diff > 0:
                        self.results_text.insert(tk.END, "📈 Stock appears UNDERVALUED\n")
                    elif diff < 0:
                        self.results_text.insert(tk.END, "📉 Stock appears OVERVALUED\n")
                    else:
                        self.results_text.insert(tk.END, "⚖️  Stock appears FAIRLY VALUED\n")
                        
                except Exception as e:
                    sys.stdout = old_stdout
                    if "Required return must be greater than growth rate" in str(e):
                        # CGM model failed, switch to Multi-Stage DDM
                        self.results_text.insert(tk.END, "⚠️  CGM Model Failed: Required return < Growth rate\n")
                        self.results_text.insert(tk.END, "🔄 Switching to Multi-Stage DDM Model...\n\n")
                        
                        # Use Multi-Stage DDM
                        self._use_multi_stage_ddm(ticker)
                        return
                    else:
                        self.results_text.insert(tk.END, f"Error during CGM calculation: {str(e)}\n")
                        
            except Exception as e:
                self.results_text.insert(tk.END, f"Error creating CGM model: {str(e)}\n")
                
        except Exception as e:
            self.results_text.insert(tk.END, f"Error: {str(e)}\n")
            if "No module named 'yfinance'" in str(e):
                self.results_text.insert(tk.END, "\nPlease install yfinance: pip install yfinance\n")
        finally:
            # Re-enable button
            self.calc_button.config(state='normal', text="Calculate Intrinsic Value")
            self.results_text.config(state='disabled')
            
            # Scroll to top
            self.results_text.see("1.0")
    
    def _use_multi_stage_ddm(self, ticker):
        """Use Multi-Stage DDM when CGM fails"""
        try:
            # Create Multi-Stage DDM model
            model = MultiStageDDM(ticker)
            
            # Capture output
            import io
            import sys
            old_stdout = sys.stdout
            new_stdout = io.StringIO()
            sys.stdout = new_stdout
            
            try:
                # Run analysis
                model.analyze_valuation(high_growth_years=5, sustainable_growth=0.025)
                
                # Get captured output
                output = new_stdout.getvalue()
                sys.stdout = old_stdout
                
                # Display results
                self.results_text.insert(tk.END, output)
                self.results_text.insert(tk.END, "\n" + "="*60 + "\n")
                self.results_text.insert(tk.END, "✅ Multi-Stage DDM Analysis Complete!\n")
                self.results_text.insert(tk.END, "This model handles high-growth stocks where CGM fails.\n")
                self.results_text.insert(tk.END, "It projects high growth for limited years, then sustainable growth.\n")
                
            except Exception as e:
                sys.stdout = old_stdout
                self.results_text.insert(tk.END, f"Error in Multi-Stage DDM: {str(e)}\n")
                
        except Exception as e:
            self.results_text.insert(tk.END, f"Error creating Multi-Stage DDM: {str(e)}\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = DividendValuationGUI(root)
    root.mainloop()













# TODO: Configure tkinter GUI

# from tkinter import*
#
# window = Tk()
# window.title("Miles to Km Converter")
# window.minsize(width=500, height=300)
# window.config(padx=40, pady=40)
#
#
# def miles_to_km():
#     miles = float(miles_input2.get())
#     km = round(miles * 1.609, 2)
#     is_equal_output1.config(text=f"{km}")
#
#
# miles_label1 = Label(text="Miles", font=("Arial", 18, "bold"))
# miles_label1.grid(column=2, row=0)
# miles_label1.config(padx=2, pady=2)
#
# is_equal_label2 = Label(text="Is equal to", font=("Arial", 18, "bold"))
# is_equal_label2.grid(column=0, row=1)
# is_equal_label2.config(padx=2, pady=2)
#
# km_label3 = Label(text="Km", font=("Arial", 18, "bold"))
# km_label3.grid(column=2, row=1)
# km_label3.config(padx=2, pady=2)
#
# is_equal_output1 = Label(text="0", width=20)
# is_equal_output1.grid(column=1, row=1)
#
# # kilometer_result_label = Label(text="0")
# # kilometer_result_label.grid(column=1, row=1)
#
# miles_input2 = Entry(width=20)
# miles_input2.grid(column=1, row=0)
#
#
# calculate_button = Button(text="Calculate", command=miles_to_km)
# calculate_button.grid(column=1, row=2)
#
#
#
# window.mainloop()


