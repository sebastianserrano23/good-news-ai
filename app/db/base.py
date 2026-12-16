from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

class Base(DeclarativeBase):
    """
    turns my classes into tables
    DeclarativeBase is SQLAlchemy's way of saying 
    'classes that inherit from me describe database tables.'
    when you write class Article(Base),
    SQLAlchemy reads the class's __tablename__ and Mapped[...]
    attributes and sets up the mapping between
    the class and the table. Without Base, Article would
    just be an ordinary class with no connection to the database.
    """
    metadata = MetaData(naming_convention=NAMING_CONVENTION)