import tkinter as tk
from tkinter import messagebox

MENU_ITEMS = [
    ("Burger", 120),
    ("Pizza", 250),
    ("Pasta", 180),
    ("Fries", 90),
    ("Salad", 110),
    ("Soda", 40),
    ("Coffee", 70)
]

def place_order():
    selected_items = []
    total_price = 0
    table_no = table_var.get()

    if table_no == "Select":
        messagebox.showwarning("No Table Selected", "Please select a table number!")
        return

    for i, var in enumerate(item_vars):
        qty = var.get()
        if qty > 0:
            food_name = MENU_ITEMS[i][0]
            food_price = MENU_ITEMS[i][1]
            selected_items.extend([food_name] * qty)
            total_price += food_price * qty

    if not selected_items:
        messagebox.showwarning("No Selection", "Please select at least one item!")
        return

    order_summary = f"Table: {table_no}\nItems: {', '.join(selected_items)}\nTotal: ₹{total_price:.2f}"
    messagebox.showinfo("Order Placed", order_summary)
    orders.append((table_no, selected_items, total_price))

def view_orders():
    if not orders:
        messagebox.showinfo("Orders", "No orders placed yet.")
        return

    orders_text = ""
    for idx, (table_no, items, total) in enumerate(orders, start=1):
        orders_text += f"Order {idx} (Table {table_no}): {', '.join(items)} | Total: ₹{total:.2f}\n"

    messagebox.showinfo("All Orders", orders_text)

root = tk.Tk()
root.title("Food Ordering System")
root.geometry("600x800")
root.configure(bg="#fff8e1")

title_font = ("Arial", 16, "bold")
default_font = ("Arial", 12)

tk.Label(root, text="Welcome to Food Ordering System", font=title_font, bg="#fff8e1", fg="#e65100").pack(pady=15)

table_frame = tk.Frame(root, bg="#fff8e1")
table_frame.pack(pady=10)
tk.Label(table_frame, text="Select Table Number:", font=default_font, bg="#fff8e1").pack(side="left", padx=10)
table_var = tk.StringVar(value="Select")
table_dropdown = tk.OptionMenu(table_frame, table_var, *[str(i) for i in range(1, 11)])
table_dropdown.config(font=default_font, bg="#ffe0b2")
table_dropdown.pack(side="left")

item_vars = []
menu_frame = tk.Frame(root, bg="#fff8e1")
menu_frame.pack(pady=10)

for name, price in MENU_ITEMS:
    frame = tk.Frame(menu_frame, bg="#fff8e1")
    frame.pack(fill="x", padx=20, pady=5)
    tk.Label(frame, text=f"{name} - ₹{price}", font=default_font, bg="#fff8e1", anchor="w").pack(side="left")
    var = tk.IntVar(value=0)
    spin = tk.Spinbox(frame, from_=0, to=10, width=5, textvariable=var, font=default_font)
    spin.pack(side="right")
    item_vars.append(var)

tk.Button(root, text="Place Order", command=place_order,
          bg="#ef6c00", fg="white", font=default_font,
          padx=10, pady=5, relief="raised", cursor="hand2").pack(pady=15)

tk.Button(root, text="View Orders", command=view_orders,
          bg="#6d4c41", fg="white", font=default_font,
          padx=10, pady=5, relief="raised", cursor="hand2").pack()

orders = []

root.mainloop()