from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Enum, Float
from .enums import Sex


class Base(DeclarativeBase):
    pass


class Passenger(Base):
    __tablename__ = "passengers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survived: Mapped[bool] = mapped_column(Boolean)
    pclass: Mapped[int] = mapped_column(Integer)
    name: Mapped[str] = mapped_column(String)
    sex: Mapped[Sex] = mapped_column(Enum(Sex), nullable=True)
    age: Mapped[float] = mapped_column(Float, nullable=True)
    siblings_spouses: Mapped[int] = mapped_column(Integer)
    parents_children: Mapped[int] = mapped_column(Integer)
    fare: Mapped[float] = mapped_column(Float, nullable=True)
