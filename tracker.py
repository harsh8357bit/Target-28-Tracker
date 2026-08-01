import tkinter as tk
from tkinter import messagebox, ttk
import csv
from datetime import datetime
import os

FILE_NAME = "life_and_study_tracker.csv"

# Financial Milestones Targets (in INR Rupees)
PHONE_COST = 100000       # ₹1 Lakh for a Premium Phone
CAR_COST = 1000000       # ₹10 Lakhs for a Mid-Sized Car
HOUSE_COST = 7500000     # ₹75 Lakhs for a Family House
TOTAL_FINANCIAL_GOAL = PHONE_COST + CAR_COST + HOUSE_COST

# Weekly Study Baseline Targets (in Minutes)
# 1.5 Hours Math (90 mins) + 45 Mins Coding daily = 135 mins daily -> ~810 mins a week
WEEKLY_STUDY_TARGET = 810  

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Net Savings (INR)", "Math Study (Mins)", "Coding Practice (Mins)", "Topic Covered"])

def calculate_metrics():
    """Aggregates savings values and study minutes straight from the local CSV storage database."""
    latest_savings = 0.0
    total_study_mins = 0
    
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            rows = list(reader)
            if len(rows) > 1:
                # Get the latest entry's cumulative savings pool
                last_row = rows[-1]
                try:
                    latest_savings = float(last_row[1])
                except (ValueError, IndexError):
                    latest_savings = 0.0
                
                # Sum study time up for current timeline tracking
                for row in rows[1:]:
                    if row and len(row) >= 4:
                        try:
                            total_study_mins += (int(row[2]) + int(row[3]))
                        except (ValueError, IndexError):
                            continue

    # Calculate financial percentages
    phone_pct = min((latest_savings / PHONE_COST) * 100, 100.0)
    car_pct = min((max(0.0, latest_savings - PHONE_COST) / CAR_COST) * 100, 100.0)
    house_pct = min((max(0.0, latest_savings - PHONE_COST - CAR_COST) / HOUSE_COST) * 100, 100.0)
    financial_overall = min((latest_savings / TOTAL_FINANCIAL_GOAL) * 100, 100.0)
    
    # Calculate study percentage profile
    study_hours = total_study_mins / 60.0
    study_pct = min((total_study_mins / WEEKLY_STUDY_TARGET) * 100, 100.0)
    
    return latest_savings, phone_pct, car_pct, house_pct, financial_overall, study_hours, study_pct

def submit_data():
    date_str = datetime.now().strftime("%Y-%m-%d")
    savings = savings_entry.get()
    math = math_entry.get()
    coding = coding_entry.get()
    topic = topic_entry.get()

    if not (savings and math and coding and topic):
        messagebox.showerror("Error", "All logging fields must be filled out!")
        return

    try:
        savings_val = float(savings)
        math_val = int(math)
        coding_val = int(coding)
        
        with open(FILE_NAME, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date_str, savings_val, math_val, coding_val, topic])
            
        refresh_dashboard()
        messagebox.showinfo("Success", "Daily metrics locked into database sheets successfully!")
        
        savings_entry.delete(0, tk.END)
        savings_entry.insert(0, str(savings_val)) # Retain current savings as next starting point
        math_entry.delete(0, tk.END)
        coding_entry.delete(0, tk.END)
        topic_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please input correct number metrics for financial assets and study times.")

def refresh_dashboard():
    """Updates progress visual modules based on live dataset calculations."""
    savings, p_pct, c_pct, h_pct, o_pct, s_hrs, s_pct = calculate_metrics()
    
    savings_lbl.config(text=f"💸 Asset Savings Fund: ₹{savings:,.2f}")
    financial_overall_lbl.config(text=f"🎯 Family Financial Milestones Reached: {o_pct:.1f}%")
    
    phone_bar['value'] = p_pct
    phone_lbl.config(text=f"📱 Premium Phone (₹1L Track) — {p_pct:.1f}%")
    
    car_bar['value'] = c_pct
    car_lbl.config(text=f"🚗 Family Car (₹10L Track) — {c_pct:.1f}%")
    
    house_bar['value'] = h_pct
    house_lbl.config(text=f"🏡 Dream House (₹75L Track) — {house_pct:.1f}%")
    
    study_lbl.config(text=f"📖 Total Upskilling Track: {s_hrs:.1f} Hours Logged")
    study_bar['value'] = s_pct

# UI Window Setup
root = tk.Tk()
root.title("Target 28: Combined Life & Study Roadmap Dashboard")
root.geometry("500x640")
root.configure(bg="#f8fafc")

# Visual Panel 1: Parents Milestone Analytics
fin_frame = tk.LabelFrame(root, text=" 📊 FAMILY FINANCIAL GOAL TRACKER ", font=("Arial", 10, "bold"), bg="#f8fafc", fg="#1e3a8a", padx=12, pady=10)
fin_frame.pack(pady=10, padx=15, fill="x")

savings_lbl = tk.Label(fin_frame, text="", font=("Arial", 11, "bold"), bg="#f8fafc", fg="#1e3a8a")
savings_lbl.pack(anchor="w", pady=2)

phone_lbl = tk.Label(fin_frame, text="", font=("Arial", 9), bg="#f8fafc")
phone_lbl.pack(anchor="w", pady=(4,0))
phone_bar = ttk.Progressbar(fin_frame, orient="horizontal", mode="determinate")
phone_bar.pack(fill="x", pady=(2,6))

car_lbl = tk.Label(fin_frame, text="", font=("Arial", 9), bg="#f8fafc")
car_lbl.pack(anchor="w", pady=(4,0))
car_bar = ttk.Progressbar(fin_frame, orient="horizontal", mode="determinate")
car_bar.pack(fill="x", pady=(2,6))

house_lbl = tk.Label(fin_frame, text="", font=("Arial", 9), bg="#f8fafc")
house_lbl.pack(anchor="w", pady=(4,0))
house_bar = ttk.Progressbar(fin_frame, orient="horizontal", mode="determinate")
house_bar.pack(fill="x", pady=(2,6))

financial_overall_lbl = tk.Label(fin_frame, text="", font=("Arial", 10, "bold"), bg="#f8fafc", fg="#10b981")
financial_overall_lbl.pack(anchor="w", pady=4)

# Visual Panel 2: Learning & Execution Hours Analytics
study_frame = tk.LabelFrame(root, text=" 📝 STUDY TIME & SKILL UPGRADE METRICS ", font=("Arial", 10, "bold"), bg="#f8fafc", fg="#b45309", padx=12, pady=10)
study_frame.pack(pady=5, padx=15, fill="x")

study_lbl = tk.Label(study_frame, text="", font=("Arial", 10, "bold"), bg="#f8fafc", fg="#b45309")
study_lbl.pack(anchor="w", pady=2)
study_bar = ttk.Progressbar(study_frame, orient="horizontal", mode="determinate")
study_bar.pack(fill="x", pady=4)

# Input Forms System Interface Panel
form_frame = tk.LabelFrame(root, text=" 📥 INPUT DAILY ENTRY RECORDS ", font=("Arial", 10, "bold"), bg="#f8fafc", fg="#475569", padx=12, pady=10)
form_frame.pack(pady=10, padx=15, fill="x")

tk.Label(form_frame, text="Current Total Net Savings Pool (₹):", bg="#f8fafc").grid(row=0, column=0, sticky="w", pady=4)
savings_entry = ttk.Entry(form_frame, width=18)
savings_entry.insert(0, "0") # Default start baseline value helper
savings_entry.grid(row=0, column=1, pady=4, padx=10, sticky="e")

tk.Label(form_frame, text="Today's JAM Math Focus Time (Mins):", bg="#f8fafc").grid(row=1, column=0, sticky="w", pady=4)
math_entry = ttk.Entry(form_frame, width=18)
math_entry.grid(row=1, column=1, pady=4, padx=10, sticky="e")

tk.Label(form_frame, text="Today's Tech Coding Time (Mins):", bg="#f8fafc").grid(row=2, column=0, sticky="w", pady=4)
coding_entry = ttk.Entry(form_frame, width=18)
coding_entry.grid(row=2, column=1, pady=4, padx=10, sticky="e")

tk.Label(form_frame, text="Main Technical Concept Cleared:", bg="#f8fafc").grid(row=3, column=0, sticky="w", pady=4)
topic_entry = ttk.Entry(form_frame, width=18)
topic_entry.grid(row=3, column=1, pady=4, padx=10, sticky="e")

# Log Button Action execution
submit_btn = ttk.Button(root, text="Log Data & Refresh Progress Indicators", command=submit_data)
submit_btn.pack(pady=12)

refresh_dashboard()
root.mainloop()
