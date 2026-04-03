import csv
from pathlib import Path
from datetime import datetime
from database.model import Base, Passenger
from database.base import engine, SessionLocal
from database.enums import Sex
from paths import EXPORT_DIR


def create_database():
    Base.metadata.create_all(engine)


def get_bool(value: str) -> bool:
    if value == "1":
        return True
    return False


def get_int(value: str) -> int:
    try:
        return int(value)
    except ValueError:
        return 0


def get_sex(value: str) -> Sex | None:
    if value == "female":
        return Sex.female
    if value == "male":
        return Sex.male
    return None


def get_float(value: str) -> float | None:
    try:
        return float(value)
    except ValueError:
        return None


def load_dataset(datafile: Path):
    try:
        with open(datafile, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            try:
                session = SessionLocal()
                for row in reader:
                    new_passenger = Passenger(
                        survived=get_bool(row.get("Survived")),
                        pclass=get_int(row.get("Pclass")),
                        name=row.get("Name"),
                        siblings_spouses=get_int(row.get("Siblings/Spouses Aboard")),
                        parents_children=get_int(row.get("Parents/Children Aboard")),
                    )
                    sex = get_sex(row.get("Sex"))
                    if sex is not None:
                        new_passenger.sex = sex
                    age = get_float(row.get("Age"))
                    if age is not None:
                        new_passenger.age = age
                    fare = get_float(row.get("Fare"))
                    if fare is not None:
                        new_passenger.fare = fare

                    session.add(new_passenger)
                session.commit()
            except Exception:
                session.rollback()
                raise Exception("Upisivanje podataka u bazu nije uspjelo.")
            finally:
                session.close()
    except FileNotFoundError:
        raise FileNotFoundError("'titanic.csv' mora biti u glavnoj mapi.")
    except OSError:
        raise OSError("'titanic.csv' nije ispravan.")


def database_empty() -> bool:
    session = SessionLocal()
    is_empty = session.query(Passenger).first() is None
    session.close()
    return is_empty


def get_data(
    survived: bool | None,
    pclass: int | None,
    sex: Sex | None,
    age_from: int,
    age_to: int,
    search_name: str,
    sort_by: str | None,
    sort_method: str,
):
    try:
        session = SessionLocal()
        query = session.query(Passenger)
        if survived is not None:
            query = query.filter(Passenger.survived == survived)
        if pclass is not None:
            query = query.filter(Passenger.pclass == pclass)
        if sex is not None:
            query = query.filter(Passenger.sex == sex)
        query = query.filter(Passenger.age >= age_from, Passenger.age <= age_to)
        if search_name:
            query = query.filter(Passenger.name.ilike(f"%{search_name}%"))
        if sort_by is not None:
            passenger_properties = {
                "Survived": Passenger.survived,
                "Pclass": Passenger.pclass,
                "Name": Passenger.name,
                "Sex": Passenger.sex,
                "Age": Passenger.age,
                "Siblings/Spouses Aboard": Passenger.siblings_spouses,
                "Parents/Children Aboard": Passenger.parents_children,
                "Fare": Passenger.fare,
            }
            order = passenger_properties.get(sort_by)
            if order is not None:
                query = (
                    query.order_by(order.asc())
                    if sort_method == "Asc"
                    else query.order_by(order.desc())
                )
        result = query.all()
    finally:
        session.close()
    return result


def count_dataset() -> int:
    try:
        session = SessionLocal()
        dataset_count = session.query(Passenger).count()
    finally:
        session.close()
    return dataset_count


def export_to_csv(headers: list, data: list[list]) -> bool:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    EXPORT_DIR.mkdir(exist_ok=True)
    export_file = EXPORT_DIR / f"titanic_{timestamp}.csv"
    with open(export_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)
    return True
