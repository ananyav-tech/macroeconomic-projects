import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

def calculate_emi(principal,annual_rate, tenure_years):
    monthly_rate= annual_rate / (12 * 100)
    n = tenure_years * 12
    if monthly_rate == 0:
        return principal / n
    
    emi = principal* monthly_rate * ( 1 + monthly_rate) ** n / \
          ((1 + monthly_rate) ** n-1)
    return emi

def generate_amortization_schedule(principal, annual_rate, tenure_years):
    monthly_rate = annual_rate / (12*100)
    n = tenure_years * 12
    emi = calculate_emi(principal, annual_rate, tenure_years)
    schedule = []
    balance = principal
    for month in range(1, n+1):
        interest_payment = balance * monthly_rate
        principal_payment = emi - interest_payment
        balance -= principal_payment
        
        if balance < 0:
            balance = 0
        schedule.append({
            "Month": month ,
            "EMI": round(emi,2),
            "Principal Paid": round(principal_payment, 2),
            "Interest Paid": round(interest_payment, 2) ,
            "Remaining Balance": round(balance, 2)
        })
    return schedule

class EMICalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Loan / EMI Calculator")
        self.root.geometry("700x700")
        self.root.resizable(False , False)
        
        self.schedule = []
        
        self.build_input_section()
        self.build_summary_section()
        self.build_table_section()
        self.build_export_button()
        
    def build_input_section(self):
        frame = ttk.LabelFrame(self.root, text= "Loan Details")
        frame.pack(fill="x", padx = 15, pady = 10)
        ttk.Label(frame,text="Loan Amount:").grid(row=0, column=0, padx = 10, pady = 8, sticky= "w")
        self.principal_entry = ttk.Entry(frame, width= 20)
        self.principal_entry.grid(row=0 , column=1, padx = 10, pady=8)
        
        ttk.Label(frame,text="Annual Interest Rate:").grid(row=1, column=0, padx = 10, pady = 8, sticky= "w")
        self.rate_entry = ttk.Entry(frame, width= 20)
        self.rate_entry.grid(row=1 , column=1, padx = 10, pady=8)
        
        ttk.Label(frame,text="Tenure Years:").grid(row=2, column=0, padx = 10, pady = 8, sticky= "w")
        self.tenure_entry = ttk.Entry(frame, width= 20)
        self.tenure_entry.grid(row=2 , column=1, padx = 10, pady=8)
        
        calculate_btn= ttk.Button(frame, text = "Calculate EMI", command= self.calculate)
        calculate_btn.grid(row= 3, column= 0, columnspan = 2, pady = 10)
        
    def build_summary_section(self):
        frame = ttk.LabelFrame(self.root, text="Summary")
        frame.pack(fill="x" , padx= 15, pady=5)
        
        self.emi_label = ttk.Label(frame, text= "Monthly EMI: -")
        self.emi_label.pack(anchor= "w" , padx=10 , pady=3)
        self.total_paid_label= ttk.Label(frame, text="Total Amount Paid: -")
        self.total_paid_label.pack(anchor="w" , padx=10, pady=3)
        self.total_interest_label = ttk.Label(frame, text="Total Interest Paid :-")
        self.total_interest_label.pack(anchor="w" , padx=10, pady=3)
        
    def build_table_section(self):
        frame = ttk.LabelFrame(self.root, text= "Amortization Schedule")
        frame.pack(fill="both" , expand=True, padx=15, pady=5)
        
        columns = ("Month", "EMI" , "Principal Paid" , "Interest Paid", "Remaining Balance")
        self.tree = ttk.Treeview(frame, columns= columns, show="headings", height=12)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
            
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command= self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left" , fill="both", expand=True)
        scrollbar.pack(side= "right", fill="y")
        
    def build_export_button(self):
        export_btn = ttk.Button(self.root, text="Export Schedule to CSV" , command= self.export_csv)
        export_btn.pack(pady=10)
        
    def calculate(self):
        try:
            principal= float(self.principal_entry.get())
            rate=float(self.rate_entry.get())
            tenure=int(self.tenure_entry.get())
            
            if principal <= 0 or rate < 0 or tenure <= 0:
             raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid positive numbers.")
            return
        emi= calculate_emi(principal, rate, tenure)
        self.schedule = generate_amortization_schedule(principal, rate, tenure)
        total_paid= emi*len(self.schedule)
        total_interest= total_paid - principal
        
        self.emi_label.config(text=f"Monthly EMI: {emi:,.2f}")
        self.total_paid_label.config(text=f"Total Amount Paid: {total_paid:,.2f}")
        self.total_interest_label.config(text=f"Total Interest Paid: { total_interest:,.2f}")
        
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        for entry in self.schedule:
            self.tree.insert("", "end", values=(
                entry["Month"],
                entry["EMI"],
                entry["Principal Paid"],
                entry["Interest Paid"],
                entry["Remaining Balance"]
            ))
    def export_csv(self):
        if not self.schedule:
            messagebox.showwarning("No Data", "Please calculate the EMI first.")
            return
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[( "CSV files", "*.csv")],
            initialfile= "amortization_schedule.csv"
        )
        
        if not filepath:
            return
        with open(filepath, mode="w", newline= "") as file:
            writer= csv.DictWriter(file, fieldnames=self.schedule[0].keys())
            writer.writeheader()
            writer.writerows(self.schedule)
            
        messagebox.showinfo("Export Successful", f"Schedule exported to:\n{filepath}")
        
def main():
        root = tk.Tk()
        app = EMICalculatorApp(root)
        root.mainloop()
        
if __name__ == "__main__":
    main()
            
        
                
        
        
            
        
        
     
        
    
