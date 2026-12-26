import tkinter as tk
from tkinter import ttk, messagebox
from calculator import calculate_vlsm


# Main Window
root = tk.Tk()
root.title("Faculty Subnet Calculator")
root.geometry("1200x650")
root.minsize(850, 500)
root.configure(bg="#f1f5f9")


# GUI Style
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Segoe UI", 10),
    rowheight=35,
    background="white"
)

style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background="#1e293b",
    foreground="white"
)


# Header
header = tk.Frame(root, bg="#0f172a", height=90)
header.pack(fill="x")

tk.Label(
    header,
    text="Faculty Subnet Calculator",
    font=("Segoe UI", 25, "bold"),
    bg="#0f172a",
    fg="white"
).pack(pady=(15, 0))

tk.Label(
    header,
    text="IPv4 & VLSM Address Planning",
    font=("Segoe UI", 12),
    bg="#0f172a",
    fg="#94a3b8"
).pack(pady=(0, 15))


# Input Section
input_frame = tk.LabelFrame(
    root,
    text="Network Configuration",
    font=("Segoe UI", 12, "bold"),
    bg="white",
    padx=15,
    pady=15
)
input_frame.pack(fill="x", padx=20, pady=15)


tk.Label(
    input_frame,
    text="Base Network:",
    bg="white"
).grid(row=0, column=0, sticky="w")

network_entry = ttk.Entry(input_frame, width=25)
network_entry.insert(0, "192.168.10.0/24")
network_entry.grid(
    row=0, column=1, padx=10, pady=10
)


# Department Inputs
departments = {
    "Students": 100,
    "Labs": 50,
    "Teachers": 25,
    "Admin": 10,
    "Servers": 10
}

entries = {}

for index, (name, hosts) in enumerate(
    departments.items()
):
    tk.Label(
        input_frame,
        text=name,
        bg="white"
    ).grid(
        row=1,
        column=index,
        padx=10,
        pady=5
    )

    entry = ttk.Entry(input_frame, width=15)
    entry.insert(0, str(hosts))

    entry.grid(
        row=2,
        column=index,
        padx=10,
        pady=5
    )

    entries[name] = entry


# Calculate Function
def calculate():

    try:
        base_network = network_entry.get().strip()

        department_data = [
            (name, int(entry.get()))
            for name, entry in entries.items()
        ]

        results = calculate_vlsm(
            base_network,
            department_data
        )

        for item in table.get_children():
            table.delete(item)

        for result in results:
            table.insert(
                "",
                "end",
                values=list(result.values())
            )

        status_label.config(
            text="Calculation Successful!",
            fg="#16a34a"
        )

    except ValueError as error:
        messagebox.showerror("Error", str(error))


# Calculate Button
tk.Button(
    input_frame,
    text="Calculate Subnets",
    command=calculate,
    bg="#2563eb",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    cursor="hand2",
    relief="flat",
    padx=20,
    pady=8
).grid(
    row=3,
    column=0,
    columnspan=5,
    pady=15
)


# Results Table
table_frame = tk.Frame(root, bg="white")
table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=5
)

columns = (
    "Department",
    "Network",
    "Prefix",
    "Mask",
    "Gateway",
    "First IP",
    "Last IP",
    "Broadcast",
    "Usable Hosts"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    table.heading(column, text=column)
    table.column(
        column,
        width=130,
        minwidth=80,
        anchor="center"
    )

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=table.xview
)

table.configure(xscrollcommand=scrollbar.set)

scrollbar.pack(side="bottom", fill="x")
table.pack(fill="both", expand=True)


# Status
status_label = tk.Label(
    root,
    text="Ready",
    bg="#f1f5f9",
    fg="#64748b",
    font=("Segoe UI", 11)
)
status_label.pack(pady=10)


calculate()

root.mainloop()py