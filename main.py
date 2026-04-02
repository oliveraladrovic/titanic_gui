from pathlib import Path
import shutil
import services
from gui import start_gui

BASE_DIR = Path(__file__).parent


def main():
    database = BASE_DIR / "titanic.db"
    datafile = BASE_DIR / "titanic.csv"
    dataset = BASE_DIR / "dataset"

    if not database.exists():
        services.create_database()

    if services.database_empty():
        try:
            services.load_dataset(datafile)
        except Exception as e:
            print(str(e))
            return
        dataset.mkdir(exist_ok=True)
        shutil.move(datafile, dataset)

    start_gui()


if __name__ == "__main__":
    main()
