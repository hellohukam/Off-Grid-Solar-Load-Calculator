import tkinter as tk
from tkinter import ttk, messagebox

class SolarCalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Off-Grid Solar Load Calculator")
        self.geometry("500x600")
        self.configure(bg="#2c3e50")
        
        self.items = []
        self._setup_ui()

    def _setup_ui(self):
        title_font = ("Segoe UI", 16, "bold")
        lbl_font = ("Segoe UI", 10)
        
        lbl_title = tk.Label(self, text="Solar Load Calculator", font=title_font, bg="#2c3e50", fg="white")
        lbl_title.pack(pady=15)

        # Input Frame
        frame_in = tk.Frame(self, bg="#2c3e50")
        frame_in.pack(fill="x", padx=20)

        # Appliance
        tk.Label(frame_in, text="Appliance Name:", bg="#2c3e50", fg="white", font=lbl_font).grid(row=0, column=0, sticky="w", pady=5)
        self.str_name = tk.StringVar()
        tk.Entry(frame_in, textvariable=self.str_name, font=lbl_font, width=20).grid(row=0, column=1, padx=5, pady=5)

        # Watts
        tk.Label(frame_in, text="Power (Watts):", bg="#2c3e50", fg="white", font=lbl_font).grid(row=1, column=0, sticky="w", pady=5)
        self.str_watts = tk.StringVar()
        tk.Entry(frame_in, textvariable=self.str_watts, font=lbl_font, width=20).grid(row=1, column=1, padx=5, pady=5)

        # Hours/Day
        tk.Label(frame_in, text="Hours/Day:", bg="#2c3e50", fg="white", font=lbl_font).grid(row=2, column=0, sticky="w", pady=5)
        self.str_hours = tk.StringVar()
        tk.Entry(frame_in, textvariable=self.str_hours, font=lbl_font, width=20).grid(row=2, column=1, padx=5, pady=5)

        # Qty
        tk.Label(frame_in, text="Quantity:", bg="#2c3e50", fg="white", font=lbl_font).grid(row=3, column=0, sticky="w", pady=5)
        self.str_qty = tk.StringVar(value="1")
        tk.Entry(frame_in, textvariable=self.str_qty, font=lbl_font, width=20).grid(row=3, column=1, padx=5, pady=5)

        btn_add = tk.Button(frame_in, text="➕ Add Appliance", bg="#3498db", fg="white", font=("Segoe UI", 10, "bold"), command=self.add_item)
        btn_add.grid(row=4, column=0, columnspan=2, pady=10, sticky="we")

        # List
        self.tree = ttk.Treeview(self, columns=("Name", "Watts", "Hours", "Qty", "Total Wh"), show="headings", height=8)
        self.tree.heading("Name", text="Appliance")
        self.tree.heading("Watts", text="Watts")
        self.tree.heading("Hours", text="Hrs/Day")
        self.tree.heading("Qty", text="Qty")
        self.tree.heading("Total Wh", text="Wh/Day")
        
        self.tree.column("Name", width=120)
        self.tree.column("Watts", width=60, anchor="center")
        self.tree.column("Hours", width=60, anchor="center")
        self.tree.column("Qty", width=50, anchor="center")
        self.tree.column("Total Wh", width=80, anchor="center")
        self.tree.pack(fill="x", padx=20, pady=10)

        # System Config
        frame_cfg = tk.Frame(self, bg="#2c3e50")
        frame_cfg.pack(fill="x", padx=20, pady=5)
        
        tk.Label(frame_cfg, text="Sun Hours:", bg="#2c3e50", fg="white", font=lbl_font).grid(row=0, column=0, sticky="w")
        self.str_sun = tk.StringVar(value="5")
        tk.Entry(frame_cfg, textvariable=self.str_sun, width=5).grid(row=0, column=1, padx=5)

        tk.Label(frame_cfg, text="System Volts:", bg="#2c3e50", fg="white", font=lbl_font).grid(row=0, column=2, sticky="w", padx=(10,0))
        self.str_volts = tk.StringVar(value="12")
        ttk.Combobox(frame_cfg, textvariable=self.str_volts, values=["12", "24", "48"], state="readonly", width=4).grid(row=0, column=3, padx=5)

        btn_calc = tk.Button(self, text="⚡ CALCULATE SYSTEM", bg="#27ae60", fg="white", font=("Segoe UI", 12, "bold"), command=self.calculate)
        btn_calc.pack(fill="x", padx=20, pady=15)

        self.lbl_result = tk.Label(self, text="Total Daily Load: 0 Wh\nRequired Solar: 0 W\nRequired Battery: 0 Ah", bg="#34495e", fg="#f1c40f", font=("Consolas", 12, "bold"), justify="left")
        self.lbl_result.pack(fill="x", padx=20, pady=5, ipady=10)

    def add_item(self):
        try:
            name = self.str_name.get()
            watts = float(self.str_watts.get())
            hours = float(self.str_hours.get())
            qty = int(self.str_qty.get())
            
            if not name: raise ValueError
            
            wh = watts * hours * qty
            self.items.append({"name": name, "watts": watts, "hours": hours, "qty": qty, "wh": wh})
            
            self.tree.insert("", "end", values=(name, watts, hours, qty, wh))
            
            self.str_name.set("")
            self.str_watts.set("")
            self.str_hours.set("")
            self.str_qty.set("1")
        except:
            messagebox.showerror("Error", "Please enter valid numeric values for Power, Hours, and Quantity.")

    def calculate(self):
        try:
            sun = float(self.str_sun.get())
            volts = float(self.str_volts.get())
            
            total_wh = sum(item["wh"] for item in self.items)
            
            # Assumptions: Inverter efficiency 85%, Battery depth of discharge 50%, System losses 20%
            adjusted_wh = total_wh / 0.85
            solar_array_w = adjusted_wh / sun / 0.8  # accounting for system losses
            
            # Battery Capacity (Ah) = Total Wh / Volts / Depth of Discharge (0.5)
            battery_ah = adjusted_wh / volts / 0.5
            
            res = (
                f"Daily Consumption: {total_wh:.2f} Wh/day\n"
                f"Recommended Solar Array: {solar_array_w:.2f} W\n"
                f"Recommended Battery Bank: {battery_ah:.2f} Ah @ {volts}V"
            )
            self.lbl_result.config(text=res)
        except:
            messagebox.showerror("Error", "Invalid Sun Hours or System Volts.")

if __name__ == "__main__":
    app = SolarCalculatorApp()
    app.mainloop()
