import os
from database.base import create_database


def main():
    if not os.path.exists("titanic.db"):
        create_database()


if __name__ == "__main__":
    main()
