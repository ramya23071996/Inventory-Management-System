import tkinter as tk
from tkinter import ttk, messagebox
from database import setup_db, add_supplier, add_stock, add_purchase_order, get_low_stock_items, get_all_stock, get_all_suppliers, get_all_purchase_orders
from export import export_stock_to_excel
import datetime

class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.create_ui()
        setup_db()
        self.load_suppliers()
        self.load_stock()
        self.load_purchase_orders()
        self.check_low_stock()

    def create_ui(self):
        tab_control = ttk.Notebook(self.root)

        self.supplier_tab = ttk.Frame(tab_control)
        self.stock_tab = ttk.Frame(tab_control)
        self.orders_tab = ttk.Frame(tab_control)

        tab_control.add(self.supplier_tab, text='Suppliers')
        tab_control.add(self.stock_tab, text='Stock')
        tab_control.add(self.orders_tab, text='Purchase Orders')

        tab_control.pack(expand=1, fill='both')

        # Suppliers UI
        self.setup_suppliers_ui()

        # Stock UI
        self.setup_stock_ui()

        # Orders UI
        self.setup_orders_ui()

    def setup_suppliers_ui(self):
        frame = self.supplier_tab

        # Entry fields
        ttk.Label(frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.supplier_name_entry = ttk.Entry(frame)
        self.supplier_name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Email:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.supplier_email_entry = ttk.Entry(frame)
        self.supplier_email_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Phone:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.supplier_phone_entry = ttk.Entry(frame)
        self.supplier_phone_entry.grid(row=2, column=1, padx=5, pady=5)

        add_btn = ttk.Button(frame, text="Add Supplier", command=self.add_supplier)
        add_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Supplier list
        self.supplier_tree = ttk.Treeview(frame, columns=('ID', 'Name', 'Email', 'Phone'), show='headings')
        self.supplier_tree.heading('ID', text='ID')
        self.supplier_tree.heading('Name', text='Name')
        self.supplier_tree.heading('Email', text='Email')
        self.supplier_tree.heading('Phone', text='Phone')
        self.supplier_tree.grid(row=4, column=0, columnspan=2, sticky='nsew')

        # Configure grid weights
        frame.grid_rowconfigure(4, weight=1)
        frame.grid_columnconfigure(1, weight=1)

    def setup_stock_ui(self):
        frame = self.stock_tab

        ttk.Label(frame, text="Item Name:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.stock_item_entry = ttk.Entry(frame)
        self.stock_item_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Supplier:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.stock_supplier_cb = ttk.Combobox(frame, state='readonly')
        self.stock_supplier_cb.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Quantity:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.stock_quantity_entry = ttk.Entry(frame)
        self.stock_quantity_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Reorder Level:").grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.stock_reorder_entry = ttk.Entry(frame)
        self.stock_reorder_entry.grid(row=3, column=1, padx=5, pady=5)

        add_btn = ttk.Button(frame, text="Add Stock Item", command=self.add_stock)
        add_btn.grid(row=4, column=0, columnspan=2, pady=10)

        export_btn = ttk.Button(frame, text="Export Stock Report", command=self.export_stock_report)
        export_btn.grid(row=5, column=0, columnspan=2)

        self.stock_tree = ttk.Treeview(frame, columns=('ID', 'Item', 'Supplier', 'Quantity', 'Reorder Level'), show='headings')
        self.stock_tree.heading('ID', text='ID')
        self.stock_tree.heading('Item', text='Item')
        self.stock_tree.heading('Supplier', text='Supplier')
        self.stock_tree.heading('Quantity', text='Quantity')
        self.stock_tree.heading('Reorder Level', text='Reorder Level')
        self.stock_tree.grid(row=6, column=0, columnspan=2, sticky='nsew')

        frame.grid_rowconfigure(6, weight=1)
        frame.grid_columnconfigure(1, weight=1)

    def setup_orders_ui(self):
        frame = self.orders_tab

        ttk.Label(frame, text="Stock Item:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.order_stock_cb = ttk.Combobox(frame, state='readonly')
        self.order_stock_cb.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Order Date (YYYY-MM-DD):").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.order_date_entry = ttk.Entry(frame)
        self.order_date_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame, text="Quantity Ordered:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.order_quantity_entry = ttk.Entry(frame)
        self.order_quantity_entry.grid(row=2, column=1, padx=5, pady=5)

        add_btn = ttk.Button(frame, text="Add Purchase Order", command=self.add_purchase_order)
        add_btn.grid(row=3, column=0, columnspan=2, pady=10)

        self.orders_tree = ttk.Treeview(frame, columns=('ID', 'Item', 'Order Date', 'Quantity'), show='headings')
        self.orders_tree.heading('ID', text='ID')
        self.orders_tree.heading('Item', text='Item')
        self.orders_tree.heading('Order Date', text='Order Date')
        self.orders_tree.heading('Quantity', text='Quantity')
        self.orders_tree.grid(row=4, column=0, columnspan=2, sticky='nsew')

        frame.grid_rowconfigure(4, weight=1)
        frame.grid_columnconfigure(1, weight=1)

    def add_supplier(self):
        name = self.supplier_name_entry.get()
        email = self.supplier_email_entry.get()
        phone = self.supplier_phone_entry.get()

        if not name:
            messagebox.showerror("Error", "Supplier name is required")
            return

        add_supplier(name, email, phone)
        messagebox.showinfo("Success", "Supplier added successfully")
        self.load_suppliers()

    def add_stock(self):
        item_name = self.stock_item_entry.get()
        supplier = self.stock_supplier_cb.get()
        quantity = self.stock_quantity_entry.get()
        reorder_level = self.stock_reorder_entry.get()

        if not item_name or not supplier or not quantity or not reorder_level:
            messagebox.showerror("Error", "Please fill all fields")
            return

        # Get supplier id from selected supplier name
        supplier_id = None
        suppliers = get_all_suppliers()
        for sup in suppliers:
            if sup[1] == supplier:
                supplier_id = sup[0]
                break
        if supplier_id is None:
            messagebox.showerror("Error", "Selected supplier not found")
            return

        try:
            quantity = int(quantity)
            reorder_level = int(reorder_level)
        except ValueError:
            messagebox.showerror("Error", "Quantity and reorder level must be numbers")
            return

        add_stock(item_name, supplier_id, quantity, reorder_level)
        messagebox.showinfo("Success", "Stock item added successfully")
        self.load_stock()

    def add_purchase_order(self):
        stock_item = self.order_stock_cb.get()
        order_date = self.order_date_entry.get()
        quantity_ordered = self.order_quantity_entry.get()

        if not stock_item or not order_date or not quantity_ordered:
            messagebox.showerror("Error", "Please fill all fields")
            return

        # Get stock id from selected item name
        stock_id = None
        stock_items = get_all_stock()
        for item in stock_items:
            if item[1] == stock_item:
                stock_id = item[0]
                break
        if stock_id is None:
            messagebox.showerror("Error", "Selected stock item not found")
            return

        try:
            quantity_ordered = int(quantity_ordered)
        except ValueError:
            messagebox.showerror("Error", "Quantity ordered must be a number")
            return

        add_purchase_order(stock_id, order_date, quantity_ordered)
        messagebox.showinfo("Success", "Purchase order added successfully")
        self.load_purchase_orders()

    def load_suppliers(self):
        for row in self.supplier_tree.get_children():
            self.supplier_tree.delete(row)

        suppliers = get_all_suppliers()
        for sup in suppliers:
            self.supplier_tree.insert('', 'end', values=sup)

        # Update supplier combobox
        self.stock_supplier_cb['values'] = [sup[1] for sup in suppliers]

    def load_stock(self):
        for row in self.stock_tree.get_children():
            self.stock_tree.delete(row)

        stock = get_all_stock()
        for item in stock:
            self.stock_tree.insert('', 'end', values=item)

        # Update stock combobox for purchase orders
        self.order_stock_cb['values'] = [item[1] for item in stock]

    def load_purchase_orders(self):
        for row in self.orders_tree.get_children():
            self.orders_tree.delete(row)

        orders = get_all_purchase_orders()
        for order in orders:
            self.orders_tree.insert('', 'end', values=order)

    def check_low_stock(self):
        low_stock_items = get_low_stock_items()
        if low_stock_items:
            msg = "Low stock alert for items:\n"
            for item in low_stock_items:
                msg += f"- {item[0]} (Quantity: {item[1]}, Reorder level: {item[2]})\n"
            messagebox.showwarning("Low Stock Alert", msg)

    def export_stock_report(self):
         stock = get_all_stock()  # fetch current stock data from database
         export_stock_to_excel(stock)  # call excel export function
         messagebox.showinfo("Export Complete", "Stock report exported to 'inventory_report.xlsx'.")


if __name__ == '__main__':
    root = tk.Tk()
    app = InventoryApp(root)
    root.geometry("700x600")
    root.mainloop()
