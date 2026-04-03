import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Treeview, Combobox, Spinbox
from services import get_data, count_dataset, export_to_csv
from database.enums import Sex


def collect_data(data_table: Treeview):
    columns = data_table["columns"]
    headers = [data_table.heading(column)["text"] for column in columns]
    data = []
    row_ids = data_table.get_children()
    if not row_ids:
        messagebox.showinfo("Upozorenje", "Nema podataka za export")
        return
    for row_id in row_ids:
        row = data_table.item(row_id)["values"]
        export_row = row[:]
        export_row[0] = "False" if row[0] == "×" else "True"
        data.append(export_row)
    success = export_to_csv(headers, data)
    if success:
        messagebox.showinfo("Obavijest", "Export uspješan")


def show_data(
    table: Treeview,
    survived_combo: Combobox,
    pclass_combo: Combobox,
    sex_combo: Combobox,
    age_from_spin: Spinbox,
    age_to_spin: Spinbox,
    stats_label: tk.Label,
    search_entry: tk.Entry,
    sort_combo: Combobox,
    sort_method_combo: Combobox,
):
    if survived_combo.get() == "Sretnici":
        survived = True
    elif survived_combo.get() == "Nesretnici":
        survived = False
    else:
        survived = None

    if pclass_combo.get() == "Svi":
        pclass = None
    else:
        pclass = int(pclass_combo.get())

    if sex_combo.get() == "male":
        sex = Sex.male
    elif sex_combo.get() == "female":
        sex = Sex.female
    else:
        sex = None

    try:
        age_from = int(age_from_spin.get())
        if age_from < 0 or age_from > 100:
            raise ValueError()
    except ValueError:
        messagebox.showinfo("Upozorenje", "Neispravna vrijednost: Age (from)")
        age_from_spin.delete(0, "end")
        age_from_spin.focus_set()
        return

    try:
        age_to = int(age_to_spin.get())
        if age_to < 0 or age_to > 100:
            raise ValueError()
    except ValueError:
        messagebox.showinfo("Upozorenje", "Neispravna vrijednost: Age (to)")
        age_to_spin.delete(0, "end")
        age_to_spin.focus_set()
        return

    if age_from > age_to:
        messagebox.showinfo(
            "Upozorenje", "Age (from) mora biti manje ili jednako Age (to)"
        )
        age_from_spin.delete(0, "end")
        age_from_spin.insert(0, 0)
        age_to_spin.delete(0, "end")
        age_to_spin.insert(0, 100)
        return

    search_name = search_entry.get().strip()

    if sort_combo.get() == "None":
        sort_by = None
    else:
        sort_by = sort_combo.get()

    sort_method = sort_method_combo.get()

    for row in table.get_children():
        table.delete(row)
    stats_label.config(text="")

    data = get_data(
        survived, pclass, sex, age_from, age_to, search_name, sort_by, sort_method
    )
    if not data:
        messagebox.showinfo(
            "Obavijest", "Ne postoje podaci koji zadovoljavaju navedene uvijete."
        )
        return

    for passenger in data:
        table.insert(
            "",
            "end",
            values=(
                "\u2714" if passenger.survived else "×",
                passenger.pclass,
                passenger.name,
                passenger.sex.name if passenger.sex is not None else "",
                int(passenger.age)
                if passenger.age is not None and passenger.age % 1 == 0
                else passenger.age,
                passenger.siblings_spouses,
                passenger.parents_children,
                passenger.fare,
            ),
        )
    dataset_count = count_dataset()
    stats_label.config(
        text=f"{len(data)}/{dataset_count} = {(len(data) / dataset_count * 100):.2f}%"
    )


def start_gui():
    #########################
    # MAIN WINDOW
    #########################
    window = tk.Tk()
    window.title("Titanic GUI")
    window.geometry("1200x800")
    main_font = ("Verdana", 10)

    #########################
    # TOP FRAME
    #########################
    top_frame = tk.Frame(window)
    top_frame.pack()

    # Survived --------------
    survived_label = tk.Label(top_frame, text="Survived:", font=main_font)
    survived_label.grid(row=0, column=0, padx=5, pady=5)
    survived = ["Svi", "Sretnici", "Nesretnici"]
    survived_combo = Combobox(top_frame, values=survived, font=main_font, width=9)
    survived_combo.set(survived[0])
    survived_combo.grid(row=0, column=1, padx=5, pady=5)

    # Pclass ----------------
    pclass_label = tk.Label(top_frame, text="Pclass:", font=main_font)
    pclass_label.grid(row=0, column=2, padx=5, pady=5)
    pclass = ["Svi", "1", "2", "3"]
    pclass_combo = Combobox(top_frame, values=pclass, font=main_font, width=4)
    pclass_combo.set(pclass[0])
    pclass_combo.grid(row=0, column=3, padx=5, pady=5)

    # Sex -------------------
    sex_label = tk.Label(top_frame, text="Sex:", font=main_font)
    sex_label.grid(row=0, column=4, padx=5, pady=5)
    sex = ["Svi", "male", "female"]
    sex_combo = Combobox(top_frame, values=sex, font=main_font, width=6)
    sex_combo.set(sex[0])
    sex_combo.grid(row=0, column=5, padx=5, pady=5)

    # Age --------------------
    age_min_label = tk.Label(top_frame, text="Age (from):", font=main_font)
    age_min_label.grid(row=0, column=6, padx=5, pady=5)
    age_from_spin = Spinbox(top_frame, from_=0, to=100, width=4)
    age_from_spin.grid(row=0, column=7, padx=5, pady=5)
    age_from_spin.insert(0, 0)
    age_max_label = tk.Label(top_frame, text="Age (to):", font=main_font)
    age_max_label.grid(row=0, column=8, padx=5, pady=5)
    age_to_spin = Spinbox(
        top_frame,
        from_=0,
        to=100,
        width=4,
    )
    age_to_spin.grid(row=0, column=9, padx=5, pady=5)
    age_to_spin.insert(0, 100)

    # Stats -----------------
    stats_label = tk.Label(top_frame, text="", font=main_font)
    stats_label.grid(row=0, column=11, padx=5, pady=5)

    # Search ----------------
    search_label = tk.Label(top_frame, text="Name search:", font=main_font)
    search_label.grid(row=1, column=0, padx=5, pady=5)
    search_entry = tk.Entry(top_frame, font=main_font, width=20)
    search_entry.grid(row=1, column=1, columnspan=2, padx=5, pady=5)

    # Sort by ---------------
    sort_label = tk.Label(top_frame, text="Sort by:", font=main_font)
    sort_label.grid(row=1, column=3, padx=5, pady=5)
    sort_options = [
        "None",
        "Survived",
        "Pclass",
        "Name",
        "Sex",
        "Age",
        "Siblings/Spouses Aboard",
        "Parents/Children Aboard",
        "Fare",
    ]
    sort_combo = Combobox(top_frame, values=sort_options, font=main_font, width=21)
    sort_combo.set(sort_options[0])
    sort_combo.grid(row=1, column=4, columnspan=3, padx=5, pady=5)
    sort_method = ["Asc", "Dsc"]
    sort_method_combo = Combobox(top_frame, values=sort_method, font=main_font, width=3)
    sort_method_combo.set(sort_method[0])
    sort_method_combo.grid(row=1, column=7, padx=5, pady=5)

    # Button Load ------------
    load_button = tk.Button(
        top_frame,
        text="Prikaži podatke",
        width=22,
        font=main_font,
        command=lambda: show_data(
            data_table,
            survived_combo,
            pclass_combo,
            sex_combo,
            age_from_spin,
            age_to_spin,
            stats_label,
            search_entry,
            sort_combo,
            sort_method_combo,
        ),
    )
    load_button.grid(row=0, column=10, padx=5, pady=5)

    # Button Export ----------
    export_button = tk.Button(
        top_frame,
        text="Export to CSV",
        width=22,
        font=main_font,
        command=lambda: collect_data(data_table),
    )
    export_button.grid(row=1, column=11, padx=5, pady=5)

    #########################
    # DATA FRAME
    #########################
    data_frame = tk.Frame(window)
    data_frame.pack(fill="both", expand=True)
    columns = {
        "Survived": (len("Survived") + 4) * 5,
        "Pclass": (len("Pclass") + 4) * 5,
        "Name": (len("Name") + 4) * 5,
        "Sex": (len("female") + 4) * 5,
        "Age": (len("Age") + 4) * 5,
        "Siblings/Spouses Aboard": (len("Siblings/Spouses Aboard") + 8) * 5,
        "Parents/Children Aboard": (len("Parents/Children Aboard") + 8) * 5,
        "Fare": (len("999.9999") + 4) * 5,
    }
    scrollbar = tk.Scrollbar(data_frame)
    scrollbar.pack(side="right", fill="y")
    data_table = Treeview(
        data_frame,
        columns=[key for key in columns.keys()],
        show="headings",
        yscrollcommand=scrollbar.set,
    )
    for heading, width in columns.items():
        data_table.heading(heading, text=heading)
        data_table.column(
            heading,
            width=width,
            anchor="center" if heading != "Name" else "w",
            stretch=False if heading != "Name" else True,
        )

    scrollbar.config(command=data_table.yview)
    data_table.pack(fill="both", expand=True)

    window.mainloop()
