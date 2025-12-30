import tkinter as tk
from tkinter import ttk, messagebox
import sv_ttk
import statistics
import re

# =========================
# Helpers
# =========================
def set_status(msg):
    status_var.set(msg)
    root.update_idletasks()

def fmt(value):
    try:
        p = precision_var.get()
        return f"{value:.{p}f}"
    except Exception:
        return str(value)

def calculate_stats():
    raw_input = numbers_entry.get()
    if raw_input.strip() == 'e.g., 1, 2, 3, 4':
        messagebox.showerror("Invalid Input", "Please enter a valid list of numbers.")
        return
    try:
        numbers = [float(x.strip()) for x in raw_input.split(",") if x.strip() != ""]
        if not numbers:
            raise ValueError

        mean_val = statistics.mean(numbers)
        median_val = statistics.median(numbers)
        try:
            mode_val = statistics.mode(numbers)
        except statistics.StatisticsError:
            mode_val = "No unique mode"
        variance_val = statistics.variance(numbers) if len(numbers) > 1 else 0
        stdev_val = statistics.stdev(numbers) if len(numbers) > 1 else 0
        min_val = min(numbers)
        max_val = max(numbers)

        result_var.set(
            f"📊 Mean: {fmt(mean_val)}\n"
            f"📌 Median: {fmt(median_val)}\n"
            f"🎯 Mode: {mode_val}\n"
            f"📈 Variance: {fmt(variance_val)}\n"
            f"📉 Std. Dev.: {fmt(stdev_val)}\n"
            f"🔽 Min: {fmt(min_val)}\n"
            f"🔼 Max: {fmt(max_val)}"
        )
        set_status("✅ Statistics calculated successfully")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid list of numbers.")

# Real-time validation: only numbers, commas, dots, and spaces
def validate_input(new_value):
    if new_value == '' or new_value == 'e.g., 1, 2, 3, 4':
        return True
    pattern = re.compile(r'^[0-9.,\s-]*$')
    return pattern.match(new_value) is not None

# =========================
# App Setup
# =========================
root = tk.Tk()
root.title("StatMate - Full Statistics Tool")
root.geometry("950x650")
root.minsize(950, 650)
sv_ttk.set_theme("light")

# =========================
# Globals
# =========================
precision_var = tk.IntVar(value=4)
status_var = tk.StringVar(value="Ready")

# =========================
# Status Bar
# =========================
ttk.Label(root, textvariable=status_var, anchor="w", font=("Segoe UI", 10), padding=(10, 5)).pack(side="bottom", fill="x")

# =========================
# Main Container
# =========================
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(expand=True, fill="both")

# --- Title ---
ttk.Label(main_frame, text="StatMate", font=("Segoe UI", 28, "bold")).pack(anchor="w", pady=(0,5))
ttk.Label(main_frame, text="Full Statistics Calculator", font=("Segoe UI", 14), foreground="#555555").pack(anchor="w", pady=(0,20))

# =========================
# Input + Precision Inline
# =========================
input_card = ttk.LabelFrame(main_frame, text="Input Numbers & Precision", padding=20)
input_card.pack(fill="x", pady=(0,20))

input_row = ttk.Frame(input_card)
input_row.pack(fill="x", pady=(5,0))

# Numbers entry with placeholder and validation
def on_entry_click(event):
    if numbers_entry.get() == 'e.g., 1, 2, 3, 4':
        numbers_entry.delete(0, "end")
        numbers_entry.config(fg='black')

def on_focusout(event):
    if numbers_entry.get() == '':
        numbers_entry.insert(0, 'e.g., 1, 2, 3, 4')
        numbers_entry.config(fg='grey')

ttk.Label(input_row, text="Numbers:", font=("Segoe UI", 11)).grid(row=0, column=0, sticky="w")
numbers_entry = tk.Entry(input_row, font=("Segoe UI", 14), width=40, fg='grey')
numbers_entry.insert(0, 'e.g., 1, 2, 3, 4')
numbers_entry.bind('<FocusIn>', on_entry_click)
numbers_entry.bind('<FocusOut>', on_focusout)
numbers_entry.grid(row=0, column=1, padx=(5,20), sticky="w")

# Validation command
vcmd = (root.register(validate_input), '%P')
numbers_entry.config(validate='key', validatecommand=vcmd)

# Decimal precision
ttk.Label(input_row, text="Decimal Precision:", font=("Segoe UI", 11)).grid(row=0, column=2, sticky="w")
precision_spinbox = ttk.Spinbox(input_row, from_=0, to=10, textvariable=precision_var, width=5, font=("Segoe UI",12))
precision_spinbox.grid(row=0, column=3, padx=(5,0), sticky="w")

# =========================
# Action Button
# =========================
calculate_btn = ttk.Button(main_frame, text="📊 Calculate Statistics", command=calculate_stats, style="Accent.TButton")
calculate_btn.pack(anchor="center", pady=(0,20), ipadx=10, ipady=10)

# =========================
# Result Panel
# =========================
result_card = ttk.LabelFrame(main_frame, text="Results", padding=20)
result_card.pack(fill="both", expand=True)

result_var = tk.StringVar(value="—")
result_label = tk.Label(result_card, textvariable=result_var, font=("Segoe UI", 16, "bold"),
                        justify="left", bg="#f7f7f7", fg="#222222", bd=2, relief="groove",
                        anchor="nw", padx=10, pady=10)
result_label.pack(fill="both", expand=True)

# =========================
# Run App
# =========================
root.mainloop()
