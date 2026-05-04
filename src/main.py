import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from process import process

# Set Up
root = tk.Tk()
root.title("PPD Budget Generating Tool")
root.geometry("700x400")
root.resizable(False, False)

input_path_var = tk.StringVar()
location_var = tk.StringVar()
year_var = tk.StringVar(value="2026")
census_vars = {}

locations = ['AGC000', 'ANC000', 'ASH000', 'AVC000', 'BAC000', 'BRS000', 'FMP000', 'GHE000', 'LCE000', 'LES000', 'LOS000', 'LSB000', 'LTS000', 'MAR000', 'MSS000', 'SBP000', 'SHC000', 'STC000', 'STS000', 'SUS000', 'WAS000', 'WES000']
year = 2026
month_names = [f'Jan {year}', f'Feb {year}', f'Mar {year}', f'Apr {year}', f'May {year}', f'Jun {year}', f'Jul {year}', f'Aug {year}', f'Sep {year}', f'Oct {year}', f'Nov {year}', f'Dec {year}']

def browse_input():
    path = filedialog.askopenfilename(
        title="Select Input Excel File",
        filetypes=[("Excel Files", "*.xlsx")]
    )
    if path:
        input_path_var.set(path)

def get_census_values():
    """
    Returns a list of census values in month order.
    Raises ValueError if any value is missing or invalid.
    """
    census = []

    for month in month_names:
        value = census_vars[month].get().strip()

        if not value:
            raise ValueError(f"Census missing for {month}")

        try:
            census.append(float(value))
        except ValueError:
            raise ValueError(f"Invalid census value for {month}: '{value}'")

    return census

def on_generate():

    input_path = input_path_var.get().strip()
    if not input_path:
        messagebox.showerror("Error", "Please select an input Excel file.")
        return

    location = location_var.get().strip()
    if not location:
        messagebox.showerror("Error", "Please enter a Location.")
        return

    year_text = year_var.get().strip()
    if not year_text:
        messagebox.showerror("Error", "Please enter a Year.")
        return

    try:
        year = int(year_text)
    except ValueError:
        messagebox.showerror("Error", "Year must be a 4-digit number.")
        return

    if year < 1000 or year > 9999:
        messagebox.showerror("Error", "Year must be a 4-digit number.")
        return

    try:
        census = get_census_values()
    except ValueError as e:
        messagebox.showerror("Error", str(e))
        return

    output_path = filedialog.asksaveasfilename(
        title="Save Output Excel File",
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx")],
        initialfile=f"Formatted-PPD-Budget-{location_var.get()}-{year_var.get()}"
    )

    if not output_path:
        return

    try:
        process(
            input_path=input_path,
            location=location,
            year=year,
            census=census,
            output_path=output_path
        )
        messagebox.showinfo(
            "Success",
            "File processed successfully!"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- GUI ----------------

padding = {'padx': 20, 'pady': 5}

# Make root columns expand evenly
for col in range(3):
    root.columnconfigure(col, weight=1)

instructions_frame = ttk.LabelFrame(root, text="Instructions")
instructions_frame.grid(row=0, column=0, columnspan=3, padx=10, pady=10, sticky="ew")
instructions_frame.columnconfigure(0, weight=1)

ttk.Label(
    instructions_frame,
    text="Input Excel File must match the format of the Financial Analytics Yardi Report excel output with parameters...",
    anchor="w",
    wraplength=600
).grid(row=0, column=0, sticky="ew", **padding)

ttk.Label(
    instructions_frame,
    text="Book: Accrual, Account Tree: ysi_bf, Report Type: 12 Month Budget, Period: 01/YYYY to 12/YYYY, Tree Level: 1",
    anchor="w",
    wraplength=600
).grid(row=1, column=0, sticky="ew", **padding)

ttk.Label(
    instructions_frame,
    text="Check Only: Decimals, Suppress Zero, Show Acct.Code",
    anchor="w",
    wraplength=600
).grid(row=2, column=0, sticky="ew", **padding)

# Input File
ttk.Label(root, text="Input Excel File").grid(row=1, column=0, sticky="e", **padding)

ttk.Entry(
    root,
    textvariable=input_path_var,
    width=45
).grid(row=1, column=1, sticky="ew", **padding)

ttk.Button(
    root,
    text="Browse...",
    command=browse_input
).grid(row=1, column=2, sticky="w", **padding)

# Location
ttk.Label(root, text="Location").grid(row=2, column=0, sticky="e", **padding)

ttk.Combobox(
    root,
    textvariable=location_var,
    values=locations,
    state="readonly",
    width=27
).grid(row=2, column=1, sticky="w", **padding)

# Year
ttk.Label(root, text="Year").grid(row=3, column=0, sticky="e", **padding)

ttk.Entry(
    root,
    textvariable=year_var,
    width=30
).grid(row=3, column=1, sticky="w", **padding)

# Monthly Census
census_frame = ttk.LabelFrame(root, text="Monthly Census")
census_frame.grid(row=4, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

# Make census columns expand evenly
for col in range(len(month_names)):
    census_frame.columnconfigure(col, weight=1)

# Month labels
for col, month in enumerate(month_names):
    ttk.Label(
        census_frame,
        text=month[:3],
        anchor="center"
    ).grid(row=0, column=col, padx=6, pady=(6, 2), sticky="ew")

# Census entry fields
for col, month in enumerate(month_names):
    var = tk.StringVar(value="")
    census_vars[month] = var

    ttk.Entry(
        census_frame,
        textvariable=var,
        width=6,
        justify="center"
    ).grid(row=1, column=col, padx=6, pady=(0, 6))

# Generate Button
ttk.Button(
    root,
    text="Generate PPD Budget",
    command=on_generate
).grid(row=5, column=1, columnspan=1, pady=25, sticky="ew")

root.mainloop()
