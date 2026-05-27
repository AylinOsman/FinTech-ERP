import tkinter as tk
import customtkinter as ctk
import sqlite3
import pandas as pd
from datetime import datetime
from tkinter import messagebox

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("green")

class CompanyApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🏢 Enterprise Resource Planning (ERP) System")
        self.geometry("900x650")

        self.is_logged_in = False
        self.create_table()

        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.pack(side="left", fill="y")

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="🏢 FinTech ERP", font=ctk.CTkFont(size=22, weight="bold"))
        self.logo_label.pack(padx=20, pady=25)

        self.btn_dashboard = ctk.CTkButton(self.sidebar_frame, text="📊 Analytics Dashboard", command=self.show_dashboard)
        self.btn_dashboard.pack(padx=20, pady=10)

        self.btn_add_data = ctk.CTkButton(self.sidebar_frame, text="➕ Add Transaction", fg_color="#2ED573", hover_color="#26AF5F", text_color="white", command=lambda: self.protected_page("add"))
        self.btn_add_data.pack(padx=20, pady=10)

        self.btn_edit_page = ctk.CTkButton(self.sidebar_frame, text="✏️ Edit Transaction", fg_color="#FFA502", hover_color="#D98C00", text_color="black", command=lambda: self.protected_page("edit"))
        self.btn_edit_page.pack(padx=20, pady=10)

        self.btn_delete_page = ctk.CTkButton(self.sidebar_frame, text="❌ Delete Record", fg_color="#FF4757", hover_color="#D33342", text_color="white", command=lambda: self.protected_page("delete"))
        self.btn_delete_page.pack(padx=20, pady=10)

        self.btn_auth = ctk.CTkButton(self.sidebar_frame, text="🔒 Manager Login", fg_color="transparent", border_width=1, command=self.handle_auth_click)
        self.sidebar_frame.pack_propagate(False)
        self.btn_auth.pack(side="bottom", padx=20, pady=25)

        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.show_dashboard()

    def create_table(self):
        conn = sqlite3.connect("company_data.db")
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                product TEXT,
                category TEXT,
                amount REAL
            )
        ''')
        conn.commit()
        conn.close()

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def protected_page(self, page_type):
        if self.is_logged_in:
            if page_type == "add": self.show_add_data()
            elif page_type == "edit": self.show_edit_page()
            elif page_type == "delete": self.show_delete_page()
        else:
            self.show_login_screen(page_type)

    def handle_auth_click(self):
        if self.is_logged_in:
            self.is_logged_in = False
            self.btn_auth.configure(text="🔒 Manager Login", fg_color="transparent")
            messagebox.showinfo("Logged Out", "Logged out successfully.")
            self.show_dashboard()
        else:
            self.show_login_screen("dashboard")

    def show_login_screen(self, target_page):
        self.clear_main_frame()

        login_box = ctk.CTkFrame(self.main_frame, corner_radius=15, fg_color=("#EAEAEA", "#232323"))
        login_box.place(relx=0.5, rely=0.5, anchor="center")

        title = ctk.CTkLabel(login_box, text="🔒 Security Verification", font=ctk.CTkFont(size=20, weight="bold"))
        title.pack(padx=40, pady=(25, 5))

        subtitle = ctk.CTkLabel(login_box, text="Credentials required for data modifications", text_color="gray")
        subtitle.pack(padx=40, pady=(0, 20))

        self.inp_username = ctk.CTkEntry(login_box, placeholder_text="Username", width=240)
        self.inp_username.pack(padx=40, pady=10)

        self.inp_password = ctk.CTkEntry(login_box, placeholder_text="Password", show="*", width=240)
        self.inp_password.pack(padx=40, pady=10)

        btn_login = ctk.CTkButton(self.login_frame if hasattr(self, 'login_frame') else login_box, text="Verify & Unlock", width=240, command=lambda: self.check_credentials(target_page))
        btn_login.pack(padx=40, pady=15)

        # СУПЕР ПОЛЕЗЕН БУТОН ЗА АВТОМАТИЧНО ПЪЛНЕНЕ НА ДАННИ ПРЕД КОМИСИЯТА
        btn_demo = ctk.CTkButton(login_box, text="⚡ Load Demo Dataset", fg_color="transparent", text_color="#2ED573", hover=False, command=self.load_demo_data)
        btn_demo.pack(padx=40, pady=(0, 15))

    def check_credentials(self, target_page):
        if self.inp_username.get() == "admin" and self.inp_password.get() == "1234":
            self.is_logged_in = True
            self.btn_auth.configure(text="🚪 Logout", fg_color="#FF4757")
            if target_page == "add": self.show_add_data()
            elif target_page == "edit": self.show_edit_page()
            elif target_page == "delete": self.show_delete_page()
            else: self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials!")

    def load_demo_data(self):
        """Пълни базата с готови данни за 1 секунда, ако потребителят иска."""
        demo_records = [
            ("Cloud Infrastructure Setup", "Hardware", 8500.00),
            ("E-Commerce Mobile App", "Software", 4200.00),
            ("Cybersecurity Audit", "Consulting", 3100.00),
            ("SaaS Monthly Licenses", "Software", 1500.00),
            ("Server Annual Support", "Support", 950.00)
        ]
        conn = sqlite3.connect("company_data.db")
        cursor = conn.cursor()
        date_str = datetime.now().strftime("%Y-%m-%d")
        for prod, cat, amt in demo_records:
            cursor.execute("INSERT INTO sales (date, product, category, amount) VALUES (?, ?, ?, ?)", (date_str, prod, cat, amt))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "5 Professional Demo records added to SQLite!")
        self.show_dashboard()

    def show_dashboard(self):
        self.clear_main_frame()
        
        top_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        top_frame.pack(fill="x", padx=20, pady=10)
        
        title = ctk.CTkLabel(top_frame, text="📊 Financial Analytics Dashboard", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(side="left")

        self.filter_var = tk.StringVar(value="All Categories")
        self.filter_combo = ctk.CTkComboBox(top_frame, values=["All Categories", "Software", "Hardware", "Consulting", "Support"], variable=self.filter_var, command=self.refresh_dashboard_data)
        self.filter_combo.pack(side="right")

        self.cards_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.cards_frame.pack(fill="x", padx=20, pady=10)

        self.table_frame = ctk.CTkFrame(self.main_frame)
        self.table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.refresh_dashboard_data()

    def refresh_dashboard_data(self, *args):
        """Преизчислява картите и таблицата според избрания филтър"""
        for widget in self.cards_frame.winfo_children(): widget.destroy()
        for widget in self.table_frame.winfo_children(): widget.destroy()

        selected_filter = self.filter_var.get()

        conn = sqlite3.connect("company_data.db")
        df = pd.read_sql_query("SELECT * FROM sales", conn)
        conn.close()

        if df.empty:
            lbl = ctk.CTkLabel(self.table_frame, text="The database is empty. Click Login -> Load Demo Data!", text_color="orange", font=ctk.CTkFont(size=14))
            lbl.pack(pady=40)
            return

        if selected_filter != "All Categories":
            df = df[df['category'] == selected_filter]

        total_revenue = df['amount'].sum() if not df.empty else 0.0
        total_sales = len(df)

        card1 = ctk.CTkFrame(self.cards_frame, width=300, height=100, corner_radius=10, fg_color=("#D1E7DD", "#0F5132"))
        card1.pack(side="left", padx=(0, 20), fill="both", expand=True)
        card1.pack_propagate(False)
        ctk.CTkLabel(card1, text="TOTAL REVENUE", font=ctk.CTkFont(size=12, weight="bold"), text_color=("#0F5132", "#A3E635")).pack(anchor="w", padx=15, pady=(15, 0))
        ctk.CTkLabel(card1, text=f"€{total_revenue:,.2f}", font=ctk.CTkFont(size=26, weight="bold")).pack(anchor="w", padx=15, pady=5)

        card2 = ctk.CTkFrame(self.cards_frame, width=300, height=100, corner_radius=10, fg_color=("#CFE2FF", "#052C65"))
        card2.pack(side="right", fill="both", expand=True)
        card2.pack_propagate(False)
        ctk.CTkLabel(card2, text="TOTAL TRANSACTIONS", font=ctk.CTkFont(size=12, weight="bold"), text_color=("#052C65", "#6EA8FE")).pack(anchor="w", padx=15, pady=(15, 0))
        ctk.CTkLabel(card2, text=str(total_sales), font=ctk.CTkFont(size=26, weight="bold")).pack(anchor="w", padx=15, pady=5)

        lbl_history = ctk.CTkLabel(self.table_frame, text=f"Ledger Records ({selected_filter}):", font=ctk.CTkFont(size=14, weight="bold"))
        lbl_history.pack(anchor="w", pady=(10, 5), padx=10)

        txt_area = tk.Text(self.table_frame, bg="#1E1E1E" if ctk.get_appearance_mode() == "Dark" else "#F9F9F9", 
                           fg="white" if ctk.get_appearance_mode() == "Dark" else "black", bd=0, font=("Consolas", 11), padx=10, pady=10)
        txt_area.pack(fill="both", expand=True, padx=5, pady=5)
        
        if df.empty:
            txt_area.insert(tk.END, "No records match the selected category filter.")
        else:
            for index, row in df.iterrows():
                txt_area.insert(tk.END, f"ID: {row['id']:<4} | {row['date']} | {row['product']:<30} | {row['category']:<12} | €{row['amount']:,.2f}\n")
        txt_area.config(state="disabled")

    def show_add_data(self):
        self.clear_main_frame()
        title = ctk.CTkLabel(self.main_frame, text="➕ Log New Financial Transaction", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(pady=20)

        self.inp_product = ctk.CTkEntry(self.main_frame, placeholder_text="Item / Service Name (e.g., License)", width=300)
        self.inp_product.pack(pady=10)

        self.inp_category = ctk.CTkComboBox(self.main_frame, values=["Software", "Hardware", "Consulting", "Support"], width=300)
        self.inp_category.pack(pady=10)

        self.inp_amount = ctk.CTkEntry(self.main_frame, placeholder_text="Gross Amount (EUR)", width=300)
        self.inp_amount.pack(pady=10)

        btn_save = ctk.CTkButton(self.main_frame, text="💾 Commit to Ledger", fg_color="#2ED573", hover_color="#26AF5F", width=300, command=self.save_data)
        btn_save.pack(pady=25)

    def save_data(self):
        prod, cat, amt = self.inp_product.get(), self.inp_category.get(), self.inp_amount.get()
        if prod == "" or amt == "":
            messagebox.showerror("Error", "All parameter fields are mandatory!")
            return
        try:
            amt_float = float(amt)
            conn = sqlite3.connect("company_data.db")
            cursor = conn.cursor()
            date_str = datetime.now().strftime("%Y-%m-%d")
            cursor.execute("INSERT INTO sales (date, product, category, amount) VALUES (?, ?, ?, ?)", (date_str, prod, cat, amt_float))
            conn.commit()
            conn.close()
            
            self.inp_product.delete(0, tk.END)
            self.inp_amount.delete(0, tk.END)
            
            lbl_success = ctk.CTkLabel(self.main_frame, text="Transaction stored successfully!", text_color="green", font=ctk.CTkFont(weight="bold"))
            lbl_success.pack(pady=5)
            self.after(2000, lbl_success.destroy)
        except ValueError:
            messagebox.showerror("Error", "Amount field must represent a strict numeric value.")

    def show_edit_page(self):
        self.clear_main_frame()
        title = ctk.CTkLabel(self.main_frame, text="✏️ Modify Existing Ledger Record", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(pady=15)

        search_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        search_frame.pack(pady=10)

        self.inp_edit_id = ctk.CTkEntry(search_frame, placeholder_text="Record Reference ID", width=180)
        self.inp_edit_id.pack(side="left", padx=5)

        btn_load = ctk.CTkButton(search_frame, text="🔍 Fetch", width=100, command=self.load_record_for_edit)
        btn_load.pack(side="left", padx=5)
        
        self.edit_prod_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Updated Item Name", width=300)
        self.edit_prod_entry.pack(pady=10)

        self.edit_cat_combo = ctk.CTkComboBox(self.main_frame, values=["Software", "Hardware", "Consulting", "Support"], width=300)
        self.edit_cat_combo.pack(pady=10)

        self.edit_amt_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Updated Amount (EUR)", width=300)
        self.edit_amt_entry.pack(pady=10)

        self.btn_update = ctk.CTkButton(self.main_frame, text="🆙 Push Updates", fg_color="#FFA502", hover_color="#D98C00", text_color="black", state="disabled", width=300, command=self.update_data)
        self.btn_update.pack(pady=20)

    def load_record_for_edit(self):
        target_id = self.inp_edit_id.get()
        if target_id == "":
            messagebox.showerror("Error", "Target parameter required.")
            return
        conn = sqlite3.connect("company_data.db")
        cursor = conn.cursor()
        cursor.execute("SELECT product, category, amount FROM sales WHERE id = ?", (target_id,))
        record = cursor.fetchone()
        conn.close()

        if record:
            self.edit_prod_entry.delete(0, tk.END)
            self.edit_prod_entry.insert(0, record[0])
            self.edit_cat_combo.set(record[1])
            self.edit_amt_entry.delete(0, tk.END)
            self.edit_amt_entry.insert(0, str(record[2]))
            self.btn_update.configure(state="normal")
        else:
            messagebox.showerror("Error", f"No record correlated with ID {target_id}.")
            self.btn_update.configure(state="disabled")

    def update_data(self):
        target_id, new_prod, new_cat, new_amt = self.inp_edit_id.get(), self.edit_prod_entry.get(), self.edit_cat_combo.get(), self.edit_amt_entry.get()
        if new_prod == "" or new_amt == "": return
        try:
            amt_float = float(new_amt)
            conn = sqlite3.connect("company_data.db")
            cursor = conn.cursor()
            cursor.execute("UPDATE sales SET product = ?, category = ?, amount = ? WHERE id = ?", (new_prod, new_cat, amt_float, target_id))
            conn.commit()
            conn.close()
            lbl_success = ctk.CTkLabel(self.main_frame, text="Record updated successfully!", text_color="green", font=ctk.CTkFont(weight="bold"))
            lbl_success.pack(pady=5)
            self.after(2000, lbl_success.destroy)
            self.btn_update.configure(state="disabled")
        except ValueError:
            messagebox.showerror("Error", "Numeric syntax error.")

    def show_delete_page(self):
        self.clear_main_frame()
        title = ctk.CTkLabel(self.main_frame, text="❌ Purge Database Record", font=ctk.CTkFont(size=22, weight="bold"))
        title.pack(pady=20)

        instructions = ctk.CTkLabel(self.main_frame, text="Input the specific identifier primary key (ID) intended for deletion:", justify="center")
        instructions.pack(pady=10)

        self.inp_delete_id = ctk.CTkEntry(self.main_frame, placeholder_text="Target ID (e.g., 3)", width=250)
        self.inp_delete_id.pack(pady=15)

        btn_confirm_delete = ctk.CTkButton(self.main_frame, text="🔥 Erase Permanently", fg_color="#FF4757", hover_color="#D33342", width=250, command=self.delete_data)
        btn_confirm_delete.pack(pady=10)

    def delete_data(self):
        target_id = self.inp_delete_id.get()
        if target_id == "": return
        conn = sqlite3.connect("company_data.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sales WHERE id = ?", (target_id,))
        if cursor.fetchone():
            cursor.execute("DELETE FROM sales WHERE id = ?", (target_id,))
            conn.commit()
            self.inp_delete_id.delete(0, tk.END)
            lbl_success = ctk.CTkLabel(self.main_frame, text="Record completely erased.", text_color="green", font=ctk.CTkFont(weight="bold"))
            lbl_success.pack(pady=5)
            self.after(2000, lbl_success.destroy)
        else:
            messagebox.showerror("Error", "Identifier not found.")
        conn.close()

if __name__ == "__main__":
    app = CompanyApp()
    app.mainloop()