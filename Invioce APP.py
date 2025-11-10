import tkinter as tk
from tkinter import ttk


class InvoiceAPP:
    def __init__(self, root):
        self.root = root
        self.root.title("Invoice Application")

        tk.Label(root, text="Customer name:").pack()

        self.customer_name = tk.Entry(root)
        self.customer_name.pack()

        frame = tk.Frame(root)
        frame.pack(pady=5)

        tk.Label(frame, text="Item").grid(row=0, column=0)
        tk.Label(frame, text="Quantity").grid(row=0, column=1)
        tk.Label(frame, text="Price").grid(row=0, column=2)

        self.item_entry = tk.Entry(frame)
        self.item_entry.grid(row=1, column=0)
        self.qty_entry = tk.Entry(frame)
        self.qty_entry.grid(row=1, column=1)
        self.price_entry = tk.Entry(frame)
        self.price_entry.grid(row=1, column=2)

        tk.Button(frame, text="Add Item", command=self.add_items).grid(row=1, column=3, padx=5)

        self.tree = ttk.Treeview(root, columns=("Item", "Quantity", "Price", "Total"), show='headings')
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(pady=10)

        self.total_var = tk.DoubleVar(value=0.00)
        tk.Label(root, text="Total:").pack()
        tk.Label(root, textvariable=self.total_var).pack()

        tk.Button(root, text="Generate Invoice", command=self.generate_invoice).pack(pady=10)

    def add_items(self):
        try:
            item = self.item_entry.get()
            quantity = int(self.qty_entry.get())
            price = float(self.price_entry.get())
            total = quantity * price
            self.tree.insert("", "end", values=(item, quantity, f"${price:.2f}", f"${total:.2f}"))

            current_total = self.total_var.get()
            self.total_var.set(current_total + total)

            self.item_entry.delete(0, tk.END)
            self.qty_entry.delete(0, tk.END)
            self.price_entry.delete(0, tk.END)
        except ValueError:
            print("Please enter valid numbers for quantity and price.")

    def generate_invoice(self):
        print("Invoice Generated")
        print(f"Customer Name: {self.customer_name.get()}")
        for item in self.tree.get_children():
            print(self.tree.item(item)["values"])
        print("Total:", f"${self.total_var.get():.2f}")
        print("Thank you for your business!")


if __name__ == "__main__":
    root = tk.Tk()
    app = InvoiceAPP(root)
    root.mainloop()


            


   




