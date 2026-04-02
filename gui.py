import tkinter as tk
from tkinter.ttk import Treeview, Combobox
from services import get_data
from database.enums import Sex


def show_data(
    table: Treeview,
    survived_combo: Combobox,
    pclass_combo: Combobox,
    sex_combo: Combobox,
):
    for row in table.get_children():
        table.delete(row)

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

    data = get_data(survived, pclass, sex)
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
    survived_label.grid(row=0, column=0, padx=5, pady=10)
    survived = ["Svi", "Sretnici", "Nesretnici"]
    survived_combo = Combobox(top_frame, values=survived, font=main_font, width=9)
    survived_combo.set(survived[0])
    survived_combo.grid(row=0, column=1, padx=5, pady=10)

    # Pclass ----------------
    pclass_label = tk.Label(top_frame, text="Pclass:", font=main_font)
    pclass_label.grid(row=0, column=2, padx=5, pady=10)
    pclass = ["Svi", "1", "2", "3"]
    pclass_combo = Combobox(top_frame, values=pclass, font=main_font, width=4)
    pclass_combo.set(pclass[0])
    pclass_combo.grid(row=0, column=3, padx=5, pady=10)

    # Sex -------------------
    sex_label = tk.Label(top_frame, text="Sex:", font=main_font)
    sex_label.grid(row=0, column=4, padx=5, pady=10)
    sex = ["Svi", "male", "female"]
    sex_combo = Combobox(top_frame, values=sex, font=main_font, width=6)
    sex_combo.set(sex[0])
    sex_combo.grid(row=0, column=5, padx=5, pady=10)

    # Button -----------------
    load_button = tk.Button(
        top_frame,
        text="Prikaži podatke",
        width=22,
        font=main_font,
        command=lambda: show_data(data_table, survived_combo, pclass_combo, sex_combo),
    )
    load_button.grid(row=0, column=6, padx=5, pady=10)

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
