from tkinter import *
from tkinter import ttk, messagebox
import backend
import database

database.connect()

window = Tk()
window.title("Inventory Management System")
window.geometry("1000x600")
window.config(bg="#f2f3f7")

name = StringVar()
code = StringVar()
category = StringVar()
purchase_price = StringVar()
sale_price = StringVar()
quantity = StringVar()
min_quantity = StringVar()
search_text = StringVar()


def clear():
    name.set("")
    code.set("")
    category.set("")
    purchase_price.set("")
    sale_price.set("")
    quantity.set("")
    min_quantity.set("")


def fill_list():
    listbox.delete(*listbox.get_children())

    for product in backend.view():
        listbox.insert("", END, values=product)


def add():
    try:
        backend.insert(
            name.get(),
            code.get(),
            category.get(),
            int(purchase_price.get()),
            int(sale_price.get()),
            int(quantity.get()),
            int(min_quantity.get())
        )

        fill_list()
        clear()
        messagebox.showinfo("Success", "Product added successfully")

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")


def select_item(event):
    selected = listbox.focus()

    if selected:
        values = listbox.item(selected, "values")

        name.set(values[1])
        code.set(values[2])
        category.set(values[3])
        purchase_price.set(values[4])
        sale_price.set(values[5])
        quantity.set(values[6])
        min_quantity.set(values[7])


def update():
    selected = listbox.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a product")
        return

    values = listbox.item(selected, "values")

    try:
        backend.update(
            int(values[0]),
            name.get(),
            code.get(),
            category.get(),
            int(purchase_price.get()),
            int(sale_price.get()),
            int(quantity.get()),
            int(min_quantity.get())
        )

        fill_list()
        clear()

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers")


def delete():
    selected = listbox.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a product")
        return

    values = listbox.item(selected, "values")

    if messagebox.askyesno("Confirm", "Delete this product?"):
        backend.delete(int(values[0]))
        fill_list()
        clear()


def search():
    listbox.delete(*listbox.get_children())

    for product in backend.search(search_text.get()):
        listbox.insert("", END, values=product)


Label(
    window,
    text="INVENTORY MANAGEMENT",
    font=("Arial", 20, "bold"),
    bg="#f2f3f7"
).pack(pady=15)

form = Frame(window, bg="#f2f3f7")
form.pack(pady=10)

fields = [
    ("Product Name", name),
    ("Product Code", code),
    ("Category", category),
    ("Purchase Price", purchase_price),
    ("Sale Price", sale_price),
    ("Quantity", quantity),
    ("Minimum Quantity", min_quantity)
]

for i, (text, variable) in enumerate(fields):
    Label(form, text=text, bg="#f2f3f7").grid(
        row=i // 4 * 2, column=i % 4, padx=10, pady=5
    )

    Entry(form, textvariable=variable, width=20).grid(
        row=i // 4 * 2 + 1, column=i % 4, padx=10, pady=5
    )


buttons = Frame(window, bg="#f2f3f7")
buttons.pack(pady=10)

Button(buttons, text="Add Product", width=15, command=add).grid(row=0, column=0, padx=5)
Button(buttons, text="Update", width=15, command=update).grid(row=0, column=1, padx=5)
Button(buttons, text="Delete", width=15, command=delete).grid(row=0, column=2, padx=5)
Button(buttons, text="Clear", width=15, command=clear).grid(row=0, column=3, padx=5)

search_frame = Frame(window, bg="#f2f3f7")
search_frame.pack(pady=10)

Entry(search_frame, textvariable=search_text, width=30).pack(side=LEFT, padx=5)
Button(search_frame, text="Search", command=search).pack(side=LEFT)

columns = (
    "id", "name", "code", "category",
    "purchase", "sale", "quantity", "minimum"
)

listbox = ttk.Treeview(
    window,
    columns=columns,
    show="headings",
    height=12
)

headings = [
    "ID", "Name", "Code", "Category",
    "Purchase Price", "Sale Price", "Quantity", "Min Quantity"
]

for col, heading in zip(columns, headings):
    listbox.heading(col, text=heading)
    listbox.column(col, width=115)

listbox.pack(padx=15, pady=15, fill=BOTH, expand=True)

listbox.bind("<<TreeviewSelect>>", select_item)

fill_list()

window.mainloop()