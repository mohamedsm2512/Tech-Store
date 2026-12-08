import customtkinter as ctk
from functools import partial
from tkinter import messagebox
from settings import setting, allowed_values
from Products import find_product, search_products, sort_products

cart = {}
order_number = 1


def get_totals():
    subtotal = 0
    for pid, qty in cart.items():
        subtotal += find_product(pid)["price"] * qty

    discount = 0
    if subtotal >= setting["discount_threshold"]:
        discount = subtotal * setting["discount_rate"]

    total = subtotal - discount
    return subtotal, discount, total


def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()


def show_products():
    clear_frame(products_frame)

    results = search_products(search_entry.get())
    results = sort_products(results, sort_menu.get())

    if len(results) == 0:
        ctk.CTkLabel(products_frame, text="No products found").pack(pady=20)
        return

    for p in results:
        row = ctk.CTkFrame(products_frame)
        row.pack(fill="x", padx=5, pady=3)

        text = f"{p['id']}. {p['name']} ({p['catagory']})\n{p['price']} {setting['currency']}"
        ctk.CTkLabel(row, text=text, justify="left", anchor="w").pack(side="left", padx=10, pady=6)

        ctk.CTkButton(row, text="Add", width=70, command=partial(add_to_cart, p["id"])).pack(side="right", padx=10)


def show_cart():
    clear_frame(cart_frame)

    if not cart:
        ctk.CTkLabel(cart_frame, text="Cart is empty").pack(pady=20)

    for pid, qty in cart.items():
        p = find_product(pid)
        row = ctk.CTkFrame(cart_frame)
        row.pack(fill="x", padx=5, pady=3)

        text = f"{p['name']}\n{p['price'] * qty} {setting['currency']}"
        ctk.CTkLabel(row, text=text, justify="left", anchor="w").pack(side="left", padx=10, pady=6)

        ctk.CTkButton(
            row, text="x", width=30, fg_color="#c0392b", hover_color="#962d22",
            command=partial(remove_from_cart, pid),
        ).pack(side="right", padx=(3, 8))
        ctk.CTkButton(row, text="+", width=30, command=partial(change_qty, pid, 1)).pack(side="right", padx=3)
        ctk.CTkLabel(row, text=str(qty), width=25).pack(side="right")
        ctk.CTkButton(row, text="-", width=30, command=partial(change_qty, pid, -1)).pack(side="right", padx=3)

    subtotal, discount, total = get_totals()
    total_label.configure(
        text=f"Subtotal: {subtotal}\nDiscount: {discount}\nTotal: {total} {setting['currency']}"
    )


def on_key(event):
    show_products()


def on_sort(choice):
    show_products()


def add_to_cart(pid):
    cart[pid] = cart.get(pid, 0) + 1
    show_cart()


def change_qty(pid, change):
    cart[pid] = cart[pid] + change
    if cart[pid] <= 0:
        del cart[pid]
    show_cart()


def remove_from_cart(pid):
    del cart[pid]
    show_cart()


def checkout():
    global order_number

    if not cart:
        messagebox.showwarning("Checkout", "Your cart is empty, add some products first")
        return

    subtotal, discount, total = get_totals()
    payment = payment_menu.get()

    answer = messagebox.askyesno("Confirm", f"Confirm payment of {total} {setting['currency']}?")
    if not answer:
        return

    receipt = f"Order No: {order_number}\n\n"
    for pid, qty in cart.items():
        p = find_product(pid)
        receipt += f"{p['name']} x {qty} = {p['price'] * qty}\n"
    receipt += f"\nSubtotal: {subtotal}"
    receipt += f"\nDiscount: {discount}"
    receipt += f"\nPayment: {payment}"
    receipt += f"\nTotal paid: {total} {setting['currency']}"
    receipt += "\n\nThank you for shopping!"

    messagebox.showinfo("Receipt", receipt)

    order_number += 1
    cart.clear()
    show_cart()


def open_settings():
    win = ctk.CTkToplevel(app)
    win.title("Settings")
    win.geometry("350x380")
    win.attributes("-topmost", True)

    ctk.CTkLabel(win, text="Store name").pack(pady=(15, 0))
    name_entry = ctk.CTkEntry(win, width=250)
    name_entry.insert(0, setting["store_name"])
    name_entry.pack()

    ctk.CTkLabel(win, text="Currency").pack(pady=(10, 0))
    currency_menu = ctk.CTkOptionMenu(win, values=allowed_values["currency"], width=250)
    currency_menu.set(setting["currency"])
    currency_menu.pack()

    ctk.CTkLabel(win, text="Discount threshold").pack(pady=(10, 0))
    threshold_entry = ctk.CTkEntry(win, width=250)
    threshold_entry.insert(0, str(setting["discount_threshold"]))
    threshold_entry.pack()

    ctk.CTkLabel(win, text="Discount rate (0 to 1)").pack(pady=(10, 0))
    rate_entry = ctk.CTkEntry(win, width=250)
    rate_entry.insert(0, str(setting["discount_rate"]))
    rate_entry.pack()

    def save():
        try:
            threshold = float(threshold_entry.get())
            rate = float(rate_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
            return

        if threshold < 0:
            messagebox.showerror("Error", "Discount threshold must be a positive number")
            return
        if rate < 0 or rate > 1:
            messagebox.showerror("Error", "Discount rate must be between 0 and 1")
            return

        setting["store_name"] = name_entry.get().strip()
        setting["currency"] = currency_menu.get()
        setting["discount_threshold"] = threshold
        setting["discount_rate"] = rate

        ctk.set_appearance_mode(setting["theme"])
        app.title(setting["store_name"])
        title_label.configure(text=setting["store_name"])
        show_products()
        show_cart()
        win.destroy()

    ctk.CTkButton(win, text="Save", command=save).pack(pady=20)


ctk.set_appearance_mode(setting["theme"])
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title(setting["store_name"])
app.geometry("1050x650")

top_frame = ctk.CTkFrame(app)
top_frame.pack(fill="x", padx=10, pady=10)
title_label = ctk.CTkLabel(top_frame, text=setting["store_name"], font=("Arial", 26, "bold"))
title_label.pack(side="left", padx=15, pady=10)
ctk.CTkButton(top_frame, text="Settings", width=100, command=open_settings).pack(side="right", padx=15)

left_frame = ctk.CTkFrame(app)
left_frame.pack(side="left", fill="both", expand=True, padx=(10, 5), pady=(0, 10))

search_entry = ctk.CTkEntry(left_frame, placeholder_text="Search by id or name")
search_entry.pack(fill="x", padx=10, pady=(10, 5))
search_entry.bind("<KeyRelease>", on_key)

sort_menu = ctk.CTkOptionMenu(left_frame, values=["Default", "Low to High", "High to Low"], command=on_sort)
sort_menu.pack(anchor="w", padx=10, pady=5)

products_frame = ctk.CTkScrollableFrame(left_frame)
products_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

right_frame = ctk.CTkFrame(app, width=380)
right_frame.pack(side="right", fill="y", padx=(5, 10), pady=(0, 10))

ctk.CTkLabel(right_frame, text="Your cart", font=("Arial", 16, "bold")).pack(pady=(10, 5))
cart_frame = ctk.CTkScrollableFrame(right_frame, width=320, height=300)
cart_frame.pack(padx=10)

total_label = ctk.CTkLabel(right_frame, text="", justify="left")
total_label.pack(pady=10)

payment_menu = ctk.CTkOptionMenu(right_frame, values=["Cash", "Credit card"], width=250)
payment_menu.pack(pady=3)
ctk.CTkButton(right_frame, text="Checkout", command=checkout, width=250).pack(pady=5)

show_products()
show_cart()

app.mainloop()
