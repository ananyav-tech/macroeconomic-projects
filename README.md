# macroeconomic-projects
Projects Included

### 1. India vs. UAE Inflation & Macroeconomic Forecasting App (`Inflation Project.py`)
A desktop application built using Python to analyze, visualize, and forecast a decade of historical inflation and Consumer Price Index (CPI) data for India and the UAE (2016–2025).

* **Key Features:**
  * **Statistical Analysis:** Computes mean inflation, annual volatility (standard deviation), maximum/minimum rates, and 10-year Compound Annual Growth Rates (CAGR) using `NumPy`.
  * **Predictive Modeling:** Implements a linear trend model (`np.polyfit`) to generate multi-year inflation forecasts through 2030.
  * **Interactive Visualizations:** Automatically generates and opens interactive SVG charts via `Pygal` comparing annual inflation, cumulative price-level effects, average inflation, and future projections.
  * **Built-in Dashboard:** Features a clean `Tkinter` desktop interface with a formatted text summary output.

### 2. Loan & EMI Amortization Schedule Calculator (`EMI Calculator.py`)
An interactive financial modeling tool designed to calculate monthly Equated Monthly Installments (EMI) and generate detailed month-by-month amortization schedules.

* **Key Features:**
  * **Loan Computation:** Computes precise monthly payments based on principal amount, annual interest rate, and tenure in years.
  * **Amortization Breakdown:** Dynamically populates a scrollable table (`ttk.Treeview`) tracking month-by-month principal paid, interest paid, and remaining loan balances.
  * **Data Export:** Includes robust error handling and a one-click CSV export utility (`csv.DictWriter`) allowing users to save their full amortization schedule locally.

---

## 🛠️ Tech Stack & Libraries
* **Language:** Python
* **GUI Framework:** Tkinter (`ttk`, `messagebox`, `filedialog`)
* **Math & Statistics:** NumPy
* **Data Visualization:** Pygal (SVG chart generation)
* **Data Export:** CSV module

 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/ananyav-tech/macroeconomic-projects.git](https://github.com/ananyav-tech/macroeconomic-projects.git)
Install required dependencies:

Bash
pip install numpy pygal
Run the applications:

For the Inflation Analysis Tool:

Bash
python "Inflation Project.py"
For the EMI Calculator:

Bash
python "EMI Calculator.py"
Created by Ananya Visakh as part of independent student research and technical project development.
