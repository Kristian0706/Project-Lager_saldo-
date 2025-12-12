# ================= TKINTER SANITY CHECK =================
try:
    import tkinter as tk
    from tkinter import ttk
    from tkinter import messagebox
except ImportError:
    print("Tkinter is NOT installed. Install Python from https://www.python.org/downloads/")
    raise SystemExit("Tkinter missing – cannot launch GUI.")

import csv

# ================= MODERN COLOR SCHEME =================
BG_COLOR = "#0f0f23"       # Deep space blue
FRAME_COLOR = "#1a1a2e"    # Dark navy
ACCENT_COLOR = "#00ff9d"   # Electric teal
ACCENT_COLOR2 = "#6c63ff"  # Purple accent
BTN_COLOR = "#16213e"      # Button blue
BTN_HOVER = "#1f4068"      # Button hover
TEXT_COLOR = "#ffffff"     # White text
ENTRY_BG = "#2d3047"       # Input field background
SUBTLE_TEXT = "#b0b0b0"    # Subtle gray text
TRANSPARENT = BG_COLOR     # Use main BG color for "transparent" effect

# ================= MODERN FONTS =================
FONT_TITLE = ("Segoe UI", 24, "bold")
FONT_HEADER = ("Segoe UI", 18, "bold")
FONT_BODY = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 10)
FONT_BTN = ("Segoe UI", 12, "bold")

# ================= MODERN STYLING =================
class ModernButton(tk.Button):
    def __init__(self, master, *args, **kwargs):
        # Extract our custom parameters first
        custom_bg = kwargs.pop('bg', BTN_COLOR)
        custom_fg = kwargs.pop('fg', TEXT_COLOR)
        custom_active_bg = kwargs.pop('activebackground', BTN_HOVER)
        custom_active_fg = kwargs.pop('activeforeground', TEXT_COLOR)
        custom_font = kwargs.pop('font', FONT_BTN)
        custom_padx = kwargs.pop('padx', 20)
        custom_pady = kwargs.pop('pady', 12)
        
        super().__init__(
            master,
            *args,
            **kwargs,
            bg=custom_bg,
            fg=custom_fg,
            activebackground=custom_active_bg,
            activeforeground=custom_active_fg,
            relief="flat",
            bd=0,
            padx=custom_padx,
            pady=custom_pady,
            font=custom_font,
            cursor="hand2"
        )
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        
    def on_enter(self, e):
        current_bg = self.cget('bg')
        if current_bg == BTN_COLOR:
            self.config(bg=BTN_HOVER)
        elif current_bg == ACCENT_COLOR:
            self.config(bg="#00cc7a")
        elif current_bg == "#ff4757":
            self.config(bg="#ff6b81")
        
    def on_leave(self, e):
        original_bg = self.master.cget('bg')
        # Reset to original colors based on context
        if self.cget('bg') in ["#00cc7a", BTN_HOVER, "#ff6b81"]:
            if self.cget('text') in ["SIGN IN", "SAVE VEHICLE", "ADD VEHICLE"]:
                self.config(bg=ACCENT_COLOR)
            elif self.cget('text') == "CONFIRM REMOVAL":
                self.config(bg="#ff4757")
            else:
                self.config(bg=BTN_COLOR)

class ModernEntry(tk.Entry):
    def __init__(self, master, *args, **kwargs):
        # Extract custom parameters to avoid conflicts
        custom_bg = kwargs.pop('bg', ENTRY_BG)
        custom_fg = kwargs.pop('fg', TEXT_COLOR)
        custom_font = kwargs.pop('font', FONT_BODY)
        
        super().__init__(
            master,
            *args,
            **kwargs,
            bg=custom_bg,
            fg=custom_fg,
            insertbackground=TEXT_COLOR,
            relief="flat",
            bd=0,
            font=custom_font,
            highlightthickness=2,
            highlightbackground=ENTRY_BG,
            highlightcolor=ACCENT_COLOR
        )

# ================= PLACEHOLDER ENTRY =================
class PlaceholderEntry(ModernEntry):
    def __init__(self, master, placeholder, *args, **kwargs):
        # Extract specific parameters before passing to parent
        placeholder_color = kwargs.pop('placeholder_color', SUBTLE_TEXT)
        default_fg = kwargs.pop('default_fg', TEXT_COLOR)
        
        super().__init__(master, *args, **kwargs)
        self.placeholder = placeholder
        self.placeholder_color = placeholder_color
        self.default_fg_color = default_fg

        self.insert(0, placeholder)
        self.config(fg=self.placeholder_color)

        self.bind("<FocusIn>", self.foc_in)
        self.bind("<FocusOut>", self.foc_out)

    def foc_in(self, *args):
        if self.get() == self.placeholder:
            self.delete(0, "end")
            self.config(fg=self.default_fg_color)

    def foc_out(self, *args):
        if not self.get():
            self.insert(0, self.placeholder)
            self.config(fg=self.placeholder_color)

# ================= GRADIENT CANVAS =================
class GradientFrame(tk.Canvas):
    def __init__(self, master, colors=("#0f0f23", "#1a1a2e"), direction="horizontal", *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.colors = colors
        self.direction = direction
        self.bind("<Configure>", self._draw_gradient)
        
    def _draw_gradient(self, event=None):
        self.delete("gradient")
        width = self.winfo_width()
        height = self.winfo_height()
        
        if self.direction == "horizontal":
            for i in range(width):
                ratio = i / width
                r = int(self._interpolate(ratio, self.colors[0], self.colors[1])[0])
                g = int(self._interpolate(ratio, self.colors[0], self.colors[1])[1])
                b = int(self._interpolate(ratio, self.colors[0], self.colors[1])[2])
                color = f"#{r:02x}{g:02x}{b:02x}"
                self.create_line(i, 0, i, height, tags=("gradient",), fill=color)
        else:
            for i in range(height):
                ratio = i / height
                r = int(self._interpolate(ratio, self.colors[0], self.colors[1])[0])
                g = int(self._interpolate(ratio, self.colors[0], self.colors[1])[1])
                b = int(self._interpolate(ratio, self.colors[0], self.colors[1])[2])
                color = f"#{r:02x}{g:02x}{b:02x}"
                self.create_line(0, i, width, i, tags=("gradient",), fill=color)
                
    def _interpolate(self, ratio, color1, color2):
        color1 = color1[1:] if color1.startswith("#") else color1
        color2 = color2[1:] if color2.startswith("#") else color2
        
        r1, g1, b1 = int(color1[0:2], 16), int(color1[2:4], 16), int(color1[4:6], 16)
        r2, g2, b2 = int(color2[0:2], 16), int(color2[2:4], 16), int(color2[4:6], 16)
        
        r = r1 + (r2 - r1) * ratio
        g = g1 + (g2 - g1) * ratio
        b = b1 + (b2 - b1) * ratio
        
        return r, g, b

# ================= MODERN LOGIN WINDOW =================
class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Motor Vault - Login")
        self.geometry("550x500")
        self.configure(bg=BG_COLOR)
        self.resizable(False, False)
        
        # Center window
        self.eval('tk::PlaceWindow . center')

        # Gradient background
        self.gradient = GradientFrame(self, colors=(BG_COLOR, "#1a1a2e"))
        self.gradient.pack(fill="both", expand=True)

        # Main container
        main_container = tk.Frame(self.gradient, bg=BG_COLOR, bd=0)
        main_container.place(relx=0.5, rely=0.5, anchor="center")

        # Logo/Title
        title_frame = tk.Frame(main_container, bg=BG_COLOR)
        title_frame.pack(pady=(0, 30))
        
        tk.Label(
            title_frame, 
            text="⚡", 
            font=("Segoe UI", 40),
            bg=BG_COLOR,
            fg=ACCENT_COLOR
        ).pack()
        
        tk.Label(
            title_frame, 
            text="MOTOR VAULT", 
            font=FONT_TITLE,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=(10, 0))
        
        tk.Label(
            title_frame, 
            text="Premium Inventory System", 
            font=FONT_SMALL,
            bg=BG_COLOR,
            fg=SUBTLE_TEXT
        ).pack()

        # Login form container
        form_frame = tk.Frame(main_container, bg=FRAME_COLOR, relief="flat", bd=0)
        form_frame.pack(padx=20, pady=10, fill="x")
        
        # Form title
        tk.Label(
            form_frame, 
            text="Login to Your Account", 
            font=FONT_HEADER,
            bg=FRAME_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=(20, 10))

        # Username Entry
        self.username_entry = PlaceholderEntry(
            form_frame, "Username"
        )
        self.username_entry.pack(pady=12, padx=30, fill="x")

        # Password Entry
        self.password_entry = PlaceholderEntry(
            form_frame, "Password"
        )
        self.password_entry.pack(pady=12, padx=30, fill="x")

        # Make password hide input when typing
        def secure_pw(event):
            if self.password_entry.get() == "Password":
                return
            self.password_entry.config(show="•")

        self.password_entry.bind("<Key>", secure_pw)

        # Login button
        login_btn = ModernButton(
            form_frame, 
            text="ACCESS SYSTEM", 
            command=self.check_login,
            bg=ACCENT_COLOR,
            fg=BG_COLOR
        )
        login_btn.pack(pady=20, padx=30, fill="x")

    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        try:
            with open("login.csv", "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["User"] == username and row["Password"] == password:
                        self.destroy()
                        app = App()
                        app.mainloop()
                        return
        except FileNotFoundError:
            messagebox.showerror("Error", "login.csv not found!")

        messagebox.showerror("Error", "Wrong username or password.")

# ================= MODERN MAIN APP =================
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Motor Vault - Premium Inventory System")
        self.geometry("1000x650")
        self.configure(bg=BG_COLOR)
        self.minsize(900, 550)

        self.inventory = self.load_inventory()

        # Header with gradient
        header = GradientFrame(self, colors=("#0f0f23", "#1a1a2e"), height=80)
        header.pack(fill="x")
        
        header_content = tk.Frame(header, bg=BG_COLOR)
        header_content.pack(fill="both", expand=True, padx=20)
        
        tk.Label(
            header_content, 
            text="⚡ MOTOR VAULT", 
            font=FONT_TITLE,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(side="left", pady=20)
        
        tk.Label(
            header_content, 
            text="Premium Inventory Management", 
            font=FONT_SMALL,
            bg=BG_COLOR,
            fg=SUBTLE_TEXT
        ).pack(side="left", padx=(10, 0), pady=20)

        # Main content area
        main_content = tk.Frame(self, bg=BG_COLOR)
        main_content.pack(fill="both", expand=True, padx=20, pady=20)

        # ========== SIDEBAR ==========
        sidebar = tk.Frame(main_content, bg=FRAME_COLOR, relief="flat", bd=0)
        sidebar.pack(side="left", fill="y", padx=(0, 20))

        # Sidebar header
        sidebar_header = tk.Frame(sidebar, bg=ACCENT_COLOR)
        sidebar_header.pack(fill="x", pady=(0, 20))
        
        tk.Label(
            sidebar_header, 
            text="CONTROL PANEL", 
            font=FONT_HEADER,
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            pady=15
        ).pack()

        # Navigation buttons
        nav_buttons = tk.Frame(sidebar, bg=FRAME_COLOR)
        nav_buttons.pack(fill="both", expand=True, padx=20, pady=10)

        def create_nav_btn(text, command, icon="➤"):
            btn_frame = tk.Frame(nav_buttons, bg=FRAME_COLOR)
            btn_frame.pack(fill="x", pady=8)
            
            btn = ModernButton(
                btn_frame, 
                text=f" {icon}  {text}", 
                command=command,
                justify="left",
                anchor="w"
            )
            btn.pack(fill="x")
            return btn

        create_nav_btn("Dashboard Overview", self.show_inventory, "📊")
        create_nav_btn("Add New Vehicle", self.add_car_window, "🚗")
        create_nav_btn("Remove Vehicle", self.remove_car_window, "🗑️")
        create_nav_btn("Financial Summary", self.total_value, "💰")

        # ========== MAIN DISPLAY AREA ==========
        display_container = tk.Frame(main_content, bg=BG_COLOR)
        display_container.pack(side="right", fill="both", expand=True)

        # Display header
        display_header = tk.Frame(display_container, bg=BG_COLOR)
        display_header.pack(fill="x", pady=(0, 15))
        
        self.display_title = tk.Label(
            display_header, 
            text="INVENTORY OVERVIEW", 
            font=FONT_HEADER,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )
        self.display_title.pack(side="left")
        
        self.stats_label = tk.Label(
            display_header, 
            text="", 
            font=FONT_SMALL,
            bg=BG_COLOR,
            fg=SUBTLE_TEXT
        )
        self.stats_label.pack(side="right")

        # Content display area with modern card
        content_card = tk.Frame(display_container, bg=FRAME_COLOR, relief="flat", bd=0)
        content_card.pack(fill="both", expand=True)

        self.text_area = tk.Text(
            content_card, 
            bg=FRAME_COLOR, 
            fg=TEXT_COLOR,
            font=("Consolas", 11),
            state="disabled",
            relief="flat",
            bd=0,
            padx=20,
            pady=20,
            wrap="word"
        )
        self.text_area.pack(side="left", fill="both", expand=True)

        # Modern scrollbar
        scroll_style = ttk.Style()
        scroll_style.theme_use('clam')
        scroll_style.configure("Modern.Vertical.TScrollbar", 
                              background=ENTRY_BG,
                              darkcolor=ENTRY_BG,
                              lightcolor=ENTRY_BG,
                              troughcolor=BG_COLOR,
                              bordercolor=BG_COLOR,
                              arrowcolor=ACCENT_COLOR,
                              relief="flat")
        
        scrollbar = ttk.Scrollbar(content_card, command=self.text_area.yview, style="Modern.Vertical.TScrollbar")
        scrollbar.pack(side="right", fill="y")
        self.text_area.configure(yscrollcommand=scrollbar.set)

        # Initial display
        self.show_inventory()

    # ---- LOAD INVENTORY ----
    def load_inventory(self):
        data = []
        try:
            with open("inventory.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data.append(row)
        except FileNotFoundError:
            messagebox.showerror("Error", "inventory.csv not found!")
        return data

    # ---- SAVE INVENTORY ----
    def save_inventory(self):
        with open("inventory.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["ID", "Brand", "Model", "Quantity", "Price"])
            writer.writeheader()
            writer.writerows(self.inventory)

    # ---- SHOW INVENTORY ----
    def show_inventory(self):
        self.display_title.config(text="INVENTORY OVERVIEW")
        total_value = sum(int(car["Quantity"]) * int(car["Price"]) for car in self.inventory)
        total_cars = sum(int(car["Quantity"]) for car in self.inventory)
        self.stats_label.config(text=f"Total: {len(self.inventory)} models • {total_cars} units • {total_value:,} kr")
        
        self.text_area.configure(state="normal")
        self.text_area.delete("1.0", "end")
        
        # Header
        self.text_area.insert("end", "🚗 MOTOR VAULT INVENTORY\n", "header")
        self.text_area.insert("end", f"Generated: {len(self.inventory)} vehicle models\n\n", "subheader")
        
        if not self.inventory:
            self.text_area.insert("end", "No vehicles in inventory.\n\n", "empty")
            self.text_area.insert("end", "Use 'Add New Vehicle' to add your first vehicle to the system.", "hint")
        else:
            # Table header
            self.text_area.insert("end", f"{'ID':<4} {'Brand':<15} {'Model':<20} {'Qty':<6} {'Price':<10} {'Total':<12}\n", "table_header")
            self.text_area.insert("end", "─" * 75 + "\n", "divider")
            
            # Table rows
            for car in self.inventory:
                total_val = int(car['Quantity']) * int(car['Price'])
                self.text_area.insert(
                    "end",
                    f"{car['ID']:<4} {car['Brand']:<15} {car['Model']:<20} "
                    f"{car['Quantity']:<6} {car['Price'] + ' kr':<10} {str(total_val) + ' kr':<12}\n",
                    "table_row"
                )
        
        self.text_area.configure(state="disabled")
        
        # Configure text tags for styling
        self.text_area.tag_configure("header", font=("Segoe UI", 16, "bold"), foreground=ACCENT_COLOR)
        self.text_area.tag_configure("subheader", font=FONT_SMALL, foreground=SUBTLE_TEXT)
        self.text_area.tag_configure("empty", font=FONT_BODY, foreground=SUBTLE_TEXT)
        self.text_area.tag_configure("hint", font=FONT_SMALL, foreground=SUBTLE_TEXT)
        self.text_area.tag_configure("table_header", font=("Consolas", 11, "bold"), foreground=ACCENT_COLOR2)
        self.text_area.tag_configure("divider", font=("Consolas", 11), foreground=SUBTLE_TEXT)
        self.text_area.tag_configure("table_row", font=("Consolas", 11))

    # ---- ADD CAR WINDOW ----
    def add_car_window(self):
        win = tk.Toplevel(self)
        win.title("Add New Vehicle - Motor Vault")
        win.geometry("450x500")
        win.configure(bg=BG_COLOR)
        win.resizable(False, False)
        
        # Center the window
        win.transient(self)
        win.grab_set()
        win.geometry(f"+{self.winfo_x()+100}+{self.winfo_y()+50}")

        # Header
        header = tk.Frame(win, bg=ACCENT_COLOR)
        header.pack(fill="x", pady=(0, 20))
        
        tk.Label(
            header, 
            text="➕ ADD NEW VEHICLE", 
            font=FONT_HEADER,
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            pady=15
        ).pack()

        # Form container
        form_container = tk.Frame(win, bg=BG_COLOR)
        form_container.pack(fill="both", expand=True, padx=40, pady=20)

        tk.Label(
            form_container, 
            text="Vehicle Details", 
            font=FONT_BODY,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(anchor="w", pady=(0, 15))

        # Form fields
        fields = [
            ("Brand", "e.g., BMW, Audi, Tesla"),
            ("Model", "e.g., Model 3, X5, A4"),
            ("Quantity", "e.g., 5"),
            ("Price (kr)", "e.g., 250000")
        ]

        entries = {}
        for field, placeholder in fields:
            tk.Label(
                form_container, 
                text=field, 
                font=FONT_SMALL,
                bg=BG_COLOR,
                fg=SUBTLE_TEXT,
                anchor="w"
            ).pack(fill="x", pady=(10, 5))
            
            entry = PlaceholderEntry(form_container, placeholder)
            entry.pack(fill="x", pady=(0, 10))
            entries[field.split()[0].lower()] = entry

        # Buttons - STÖRRE KNAPPAR
        btn_frame = tk.Frame(form_container, bg=BG_COLOR)
        btn_frame.pack(fill="x", pady=(2, 0))
        
        def save_car():
            # Basic validation
            if not all([entries["brand"].get(), entries["model"].get(), entries["quantity"].get(), entries["price"].get()]):
                messagebox.showerror("Error", "All fields are required!")
                return
                
            if entries["brand"].get() == "e.g., BMW, Audi, Tesla" or entries["model"].get() == "e.g., Model 3, X5, A4":
                messagebox.showerror("Error", "Please enter actual brand and model!")
                return
                
            try:
                quantity = int(entries["quantity"].get())
                price = int(entries["price"].get())
            except ValueError:
                messagebox.showerror("Error", "Quantity and Price must be numbers!")
                return

            new = {
                "ID": str(len(self.inventory) + 1),
                "Brand": entries["brand"].get(),
                "Model": entries["model"].get(),
                "Quantity": str(quantity),
                "Price": str(price)
            }
            self.inventory.append(new)
            self.save_inventory()
            win.destroy()
            self.show_inventory()
            messagebox.showinfo("Success", "Vehicle added successfully!")

        # STÖRRE SAVE-KNAPP
        save_btn = ModernButton(
            btn_frame, 
            text="➕ ADD VEHICLE", 
            command=save_car,
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            pady=15,
            font=("Segoe UI", 14, "bold")
        )
        save_btn.pack(fill="x", pady=(0, 10))
        
        # STÖRRE CANCEL-KNAPP
        cancel_btn = ModernButton(
            btn_frame, 
            text="❌ CANCEL", 
            command=win.destroy,
            pady=12,
            font=("Segoe UI", 12)
        )
        cancel_btn.pack(fill="x")

    # ---- REMOVE CAR ----
    def remove_car_window(self):
        win = tk.Toplevel(self)
        win.title("Remove Vehicle - Motor Vault")
        win.geometry("500x500")  
        win.configure(bg=BG_COLOR)
        win.resizable(False, False)
        
        # Center the window
        win.transient(self)
        win.grab_set()
        win.geometry(f"+{self.winfo_x()+150}+{self.winfo_y()+100}")

        
        header = tk.Frame(win, bg="#ff4757")
        header.pack(fill="x", pady=(0, 20))
        
        tk.Label(
            header, 
            text="🗑️ REMOVE VEHICLE", 
            font=FONT_HEADER,
            bg="#ff4757",
            fg=BG_COLOR,
            pady=15
        ).pack()

        
        content = tk.Frame(win, bg=BG_COLOR)
        content.pack(fill="both", expand=True, padx=40, pady=20)

        tk.Label(
            content, 
            text="Enter Vehicle ID to Remove", 
            font=FONT_BODY,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=(0, 15))

        entry = PlaceholderEntry(content, "Vehicle ID")
        entry.pack(fill="x", pady=(0, 15))

        # Vehicle info display
        info_frame = tk.Frame(content, bg=ENTRY_BG, relief="flat", bd=0)
        info_frame.pack(fill="x", pady=(0, 20))
        
        info_label = tk.Label(
            info_frame, 
            text="Enter a valid Vehicle ID", 
            font=FONT_SMALL,
            bg=ENTRY_BG,
            fg=SUBTLE_TEXT,
            wraplength=350,
            justify="left",
            pady=12,
            padx=15
        )
        info_label.pack(fill="x")

        def update_info(*args):
            car_id = entry.get()
            for car in self.inventory:
                if car["ID"] == car_id:
                    info_label.config(
                        text=f"🚗 {car['Brand']} {car['Model']}\n"
                             f"Quantity: {car['Quantity']} • Price: {car['Price']} kr\n"
                             f"Total Value: {int(car['Quantity']) * int(car['Price']):,} kr",
                        fg=TEXT_COLOR
                    )
                    return
            info_label.config(text="Vehicle ID not found", fg="#ff4757")

        entry.bind("<KeyRelease>", update_info)

        # Borttagningsknappar
        btn_frame = tk.Frame(content, bg=BG_COLOR)
        btn_frame.pack(fill="x", pady=(10, 0))

        def remove_car():
            car_id = entry.get().strip()
            if not car_id or car_id == "Vehicle ID":
                messagebox.showerror("Error", "Please enter a Vehicle ID!")
                return
                
            found = False
            for car in self.inventory:
                if car["ID"] == car_id:
                    self.inventory.remove(car)
                    found = True
                    break

            if found:
                # Uppdatera alla ID:n
                for i, car in enumerate(self.inventory):
                    car["ID"] = str(i + 1)
                self.save_inventory()
                win.destroy()
                self.show_inventory()
                messagebox.showinfo("Success", "Vehicle removed successfully!")
            else:
                messagebox.showerror("Error", "Vehicle ID not found.")

        # STÖRRE BORTTAGNINGS-KNAPP
        remove_btn = ModernButton(
            btn_frame, 
            text="🗑️ CONFIRM REMOVAL", 
            command=remove_car,
            bg="#ff4757",
            fg=BG_COLOR,
            pady=15,
            font=("Segoe UI", 14, "bold")
        )
        remove_btn.pack(fill="x", pady=(0, 10))
        
        # STÖRRE CANCEL-KNAPP
        cancel_btn = ModernButton(
            btn_frame, 
            text="↩️ CANCEL", 
            command=win.destroy,
            pady=12,
            font=("Segoe UI", 12)
        )
        cancel_btn.pack(fill="x")

    # ---- TOTAL VALUE ----
    def total_value(self):
        total = 0
        total_cars = 0
        for car in self.inventory:
            total += int(car["Quantity"]) * int(car["Price"])
            total_cars += int(car["Quantity"])
        
        messagebox.showinfo(
            "Financial Summary - Motor Vault", 
            f"💰 TOTAL INVENTORY VALUE\n\n"
            f"• Vehicle Models: {len(self.inventory):,}\n"
            f"• Total Units: {total_cars:,}\n"
            f"• Total Value: {total:,} kr\n\n"
            f"Average per vehicle: {total//total_cars if total_cars > 0 else 0:,} kr"
        )


# ----------------------
# START PROGRAM
# ----------------------
if __name__ == "__main__":
    login = LoginWindow()
    login.mainloop()