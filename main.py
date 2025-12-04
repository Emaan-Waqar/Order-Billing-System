import tkinter as tk
from tkinter import ttk


BG = "#f2f2f2"
CARD = "#ffffff"
PRIMARY = "#4CAF50"
DANGER = "#e74c3c"
WARNING = "#f39c12"
TEXT = "#333333"


window = tk.Tk()
window.title("Restaurant Billing System")
window.state("zoomed")
window.config(bg=BG)


main_canvas = tk.Canvas(window, bg=BG, highlightthickness=0)
main_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)


scrollbar = ttk.Scrollbar(window, orient="vertical", command=main_canvas.yview)
scrollbar.pack(side=tk.RIGHT, fill="y")


main_canvas.configure(yscrollcommand=scrollbar.set)


content_frame = tk.Frame(main_canvas, bg=BG)
main_canvas.create_window((0, 0), window=content_frame, anchor="nw")


def update_scroll_region(event):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))


content_frame.bind("<Configure>", update_scroll_region)


def _on_mousewheel(event):
    main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


window.bind_all("<MouseWheel>", _on_mousewheel)


header = tk.Label(content_frame, text="Restaurant Billing System",
                  font=("Arial Rounded MT Bold", 28), bg=BG, fg=TEXT)
header.pack(pady=20)


card = tk.Frame(content_frame, bg=CARD, highlightbackground="#ddd", highlightthickness=1)
card.pack(padx=20, pady=10, fill="x")


title = tk.Label(card, text="Menu Items",
                 font=("Arial Rounded MT Bold", 20), bg=CARD, fg=TEXT)
title.pack(pady=10)


menu_frame = tk.Frame(card, bg=CARD)
menu_frame.pack(pady=10)


menu_items = {
    "Halwa Puri": 700,
    "Chezious Pizza": 2000,
    "Fried Rice": 500,
    "Chicken Biryani": 300,
    "Paneer Tikka": 500,
    "Chicken Karahi": 1200,
    "Mutton Nihari": 1300,
    "Roti": 50,
    "Vanilla Milkshake": 250
}


qty_vars = {}


for item, price in menu_items.items():
    row = tk.Frame(menu_frame, bg=CARD)
    row.pack(pady=6, fill="x")


    tk.Label(row, text=f"{item} (PKR {price})",
             font=("Arial", 14), bg=CARD).pack(side="left", padx=20)


    qty_vars[item] = tk.IntVar()
    tk.Entry(row, textvariable=qty_vars[item],
             width=8, font=("Arial", 14), relief="solid", bd=10).pack(side="right", padx=20)


bill_frame = tk.Frame(content_frame, bg=CARD,
                      highlightbackground="#ddd", highlightthickness=1)
bill_frame.pack(pady=20, padx=20, fill="both")


bill_title = tk.Label(bill_frame, text="Bill Summary",
                      font=("Arial Rounded MT Bold", 20), bg=CARD)
bill_title.pack(pady=10)


bill_text = tk.Text(bill_frame, width=100, height=12,
                    font=("Consolas", 11), bd=0)
bill_text.pack(padx=10, pady=10)


def calculate_bill():
    bill_text.delete(1.0, tk.END)
    bill_text.insert(tk.END, "---------------------- BILL SUMMARY ----------------------\n")


    subtotal = 0
    for item, price in menu_items.items():
        qty = qty_vars[item].get()
        if qty > 0:
            amount = qty * price
            subtotal += amount
            bill_text.insert(tk.END, f"{item:30} x {qty:<3} = PKR {amount:>6}\n")


    tax = round(subtotal * 0.05, 2)
    total = subtotal + tax


    bill_text.insert(tk.END, "\n-----------------------------------------------------------\n")
    bill_text.insert(tk.END, f"Subtotal                 : PKR {subtotal:>6}\n")
    bill_text.insert(tk.END, f"GST (5%)                 : PKR {tax:>6}\n")
    bill_text.insert(tk.END, f"Total Amount             : PKR {total:>6}\n")
    bill_text.insert(tk.END, "------------------------------------------------------------\n")
    bill_text.insert(tk.END, "\nThank you for dining with us!\n")


def clear_all():
    for var in qty_vars.values():
        var.set(0)
    bill_text.delete(1.0, tk.END)


def exit_app():
    window.destroy()


btn_frame = tk.Frame(content_frame, bg=BG)
btn_frame.pack(pady=20)


ttk.Style().configure("TButton", padding=6, font=("Arial", 12))


ttk.Button(btn_frame, text="Calculate Bill", command=calculate_bill).grid(row=0, column=0, padx=15)
ttk.Button(btn_frame, text="Clear", command=clear_all).grid(row=0, column=1, padx=15)
ttk.Button(btn_frame, text="Exit", command=exit_app).grid(row=0, column=2, padx=15)


window.mainloop()





