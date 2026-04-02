import tkinter as tk
from tkinter.ttk import Treeview
from services import get_data


def show_data(table: Treeview):
    for row in table.get_children():
        table.delete(row)
    data = get_data()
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
    load_button = tk.Button(
        top_frame,
        text="Prikaži podatke",
        width=22,
        font=main_font,
        command=lambda: show_data(data_table),
    )
    load_button.grid(row=0, column=2, padx=5, pady=10)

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
