import services
from gui import start_gui
from paths import DATA_FILE, DATA_BASE


def main():
    if not DATA_BASE.exists():
        services.create_database()

    if services.database_empty():
        try:
            services.load_dataset(DATA_FILE)
        except Exception as e:
            print(str(e))
            return

    start_gui()


if __name__ == "__main__":
    main()
