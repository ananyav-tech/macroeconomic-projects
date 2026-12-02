import tkinter as tk
from tkinter import ttk
import numpy as np
import pygal
from pygal.style import Style
import webbrowser
import os

years = list(range(2016,2026))
india_inflation =[4.90 , 3.30 ,3.90 , 3.70 ,6.60 , 5.10 , 6.70 , 5.60 , 5.00 , 2.40]
uae_inflation= [1.62 , 1.97, 3.07,-1.93,-2.08 , 0.18 , 4.68, 1.63, 1.66 , 1.30]
india_index =[ 104.90 , 108.36 , 112.59 , 116.75 , 124.46 , 130.81 , 139.57, 147.39 , 154.76, 158.47]
uae_index= [ 101.62 , 103.62, 106.80 , 104.74, 102.56, 102.75, 107.56 , 109.31, 111.12 , 112.57]

def compute_stats(series):
    return {
        "Mean (%)": round(np.mean(series),2),
        "Std Dev (%)": round(np.std(series, ddof =1),2),
        "Max (%)": round(np.max(series), 2),
        "Min (%)": round(np.min(series),2),
        }
        
india_stats = compute_stats(india_inflation)
uae_stats = compute_stats(uae_inflation)

def cagr(index_series, n_years):
    start, end = index_series[0], index_series[-1]
    return round(((end/start) ** (1 / n_years) -1) * 100 , 2)

india_cagr = cagr([100] + india_index , 10)
uae_cagr = cagr([100] + uae_index , 10)

forecast_years = list(range(2026 , 2031 ))

def linear_forecast(years_hist, values_hist , years_future):
    slope, intercept = np.polyfit(years_hist, values_hist, 1)
    return [round(slope*y + intercept, 2) for y in years_future]

india_forecast_inflation = linear_forecast(years, india_inflation, forecast_years)
uae_forecast_inflation = linear_forecast(years, uae_inflation, forecast_years)

def project_index(last_index, forecast_pct_list):
    idx = last_index
    projected = []
    for pct in forecast_pct_list:
        idx = idx*(1+pct / 100)
        projected.append(round(idx, 2))
    return projected

india_forecast_index = project_index(india_index[-1], india_forecast_inflation)
uae_forecast_index  = project_index(uae_index[-1], uae_forecast_inflation)

CHART_STYLE = Style(colors= ("blue","purple" , "lightblue" , "orchid"))
try:
    CHART_FOLDER = os.path.dirname(os.path.abspath(__file__))
except NameError:
    CHART_FOLDER = os.getcwd()
        
def open_chart(filename):
    path = os.path.join(CHART_FOLDER, filename)
    webbrowser.open("file://" + path)
    
def build_graph1():
    chart = pygal.Line(style=CHART_STYLE, x_label_rotation =20)
    chart.title = "Graph 1: India vs UAE Annual Inflation ( 2016 - 2025)"
    chart.x_labels =[str(y) for y in years]
    chart.add("India", india_inflation)
    chart.add("UAE", uae_inflation)
    chart.render_to_file(os.path.join(CHART_FOLDER, "graph1_annual_inflation.svg"))
    open_chart("graph1_annual_inflation.svg")
    
def build_graph2():
    chart = pygal.Line(style=CHART_STYLE, x_label_rotation =20)
    chart.title = "Graph 2: Cumulative Price-Level Effect(Index, base=100)"
    chart.x_labels =[str(y) for y in years]
    chart.add("India", india_index)
    chart.add("UAE", uae_index)
    chart.render_to_file(os.path.join(CHART_FOLDER, "graph2_cumulative_price_level_effect.svg"))
    open_chart("graph2_cumulative_price_level_effect.svg")
    
    
def build_graph3():
    chart = pygal.Bar(style=CHART_STYLE)
    chart.title = "Graph 3: Average Annual Inflation(2016-2025)"
    chart.x_labels =["India" ,"UAE"]
    chart.add("Average Inflation(%)", [india_stats["Mean (%)"], uae_stats["Mean (%)"]])
    chart.render_to_file(os.path.join(CHART_FOLDER, "graph3_average_annual_inflation.svg"))
    open_chart("graph3_average_annual_inflation.svg")
    
def build_graph4():
    chart = pygal.Line(style=CHART_STYLE, x_label_rotation =20)
    chart.title = "Graph 4:Inflation Forecast 2026-2030(MODEL ESTIMATE- Linear trend)"
    all_years= years + forecast_years
    chart.x_labels =[str(y) for y in all_years]
    india_actual_padded = india_inflation + [None] * len(forecast_years)
    uae_actual_padded = uae_inflation + [None] * len(forecast_years)
    india_forecast_padded = [None] * len(years) + india_forecast_inflation
    uae_forecast_padded = [None] * len(years) + uae_forecast_inflation
    chart.add("India(actual)", india_actual_padded)
    chart.add("UAE(actual)", uae_actual_padded)
    chart.add("India(forecast)", india_forecast_padded)
    chart.add("UAE(forecast)", uae_forecast_padded)
    chart.render_to_file(os.path.join(CHART_FOLDER, "graph4_forecast.svg"))
    open_chart("graph4_forecast.svg") 
    
class Inflation(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("India v/s UAE - Inflation Ananlysis")
        self.geometry("700x600")
        title = tk.Label(self, text= "India V/S UAE _ INFLATION ANALYSIS", font =("Arial", 18 , "bold"))
        title.pack(pady = 15)
        subtitle = tk.Label(self, text= "Click a Button to open an interactive graph in your browser", font =("Arial", 11 , "bold"),fg= ("gray"))
        subtitle.pack(pady = 15)
        btn_frame= tk.Frame(self)
        btn_frame.pack(pady = 10)
        tk.Button(btn_frame, text= "Graph 1 : Annual Inflation", width= 35 , height = 2, command = build_graph1, bg = "white").pack(pady=5)
        tk.Button(btn_frame, text= "Graph 2 : Cumulative Price Index", width= 35 , height = 2, command = build_graph2, bg = "white").pack(pady=5)
        tk.Button(btn_frame, text= "Graph 3 : Average Inflation", width= 35 , height = 2, command = build_graph3, bg = "white").pack(pady=5)
        tk.Button(btn_frame, text= "Graph 4 : Forecast Chart(2026-2030)", width= 35 , height = 2, command = build_graph4, bg = "white").pack(pady=5)
        ttk.Separator(self, orient="horizontal").pack(fill="x", padx=20, pady=5)
        stats_frame = tk.Frame(self)
        stats_frame.pack(padx=20, fill="both",expand = True)
        text= tk.Text(stats_frame, font=("Consolas" , 10), height= 18, wrap= "word")
        text.pack(fill="both", expand=True)
        text.insert("end", "PYTHON ANALYSIS SUMMARY\n")
        text.insert("end", "*"* 52 + "\n\n")
        text.insert("end", "INDIA\n")
        text.insert("end", f" Mean Inflation:          { india_stats['Mean (%)']}%\n")
        text.insert("end", f"Std deviation ( volatility):  { india_stats['Std Dev (%)']}%\n")
        text.insert("end", f" Maximum:          {india_stats['Max (%)']}%\n")
        text.insert("end", f" Minimum:          {india_stats['Min (%)']}%\n")
        text.insert("end", f" Compound price growth (CAGR): { india_cagr}% per year\n\n")
            
        text.insert("end", "UAE\n")
        text.insert("end", f" Mean Inflation:          { uae_stats['Mean (%)']}%\n")
        text.insert("end", f"Std deviation ( volatility):  { uae_stats['Std Dev (%)']}%\n")
        text.insert("end", f" Maximum:          {uae_stats['Max (%)']}%\n")
        text.insert("end", f" Minimum:          {uae_stats['Min (%)']}%\n")
        text.insert("end", f" Compound price growth (CAGR): { uae_cagr}% per year\n\n")
            
        text.insert("end","MODEL ESTIMATE - Forecast 2026-2030 (linear trend)\n")
        text.insert("end", "*" * 52 + "\n")
        text.insert("end" , "Year India Forecast (%)  Uae Forecast (%) \n")
        
        for y , i_val, u_val in zip(forecast_years, india_forecast_inflation, uae_forecast_inflation):
            text.insert("end", f"{y}  {i_val:>6}      {u_val:>6} \n")    
        text.configure(state = "disabled")
        
            
if __name__ =="__main__":
    app = Inflation()
    app.mainloop()
    
    
