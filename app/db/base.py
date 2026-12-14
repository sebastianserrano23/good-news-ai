from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    """
    turns my classes into tqables
    DeclavritiveBase is SQLAlchemy's way of saying 
    'classes that inherit from me describe database tables.'
    when you write class Article(Base),
    SQLAlchemy reads the class's __tablename__ and Mapped[...]
    attributes and sets up the mapping between
    the class and the table. Without Base, Article would
    just be an ordinary class with no connection to the database.
    """
    pass