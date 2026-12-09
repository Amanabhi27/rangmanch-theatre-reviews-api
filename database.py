from sqlmodel import SQLModel,Session, create_engine

DATABASE_URL = "sqlite:///reviews.db"

engine= create_engine(DATABASE_URL, echo=True)

def create_tables():
    """create all tables defined by sqlmodel class"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency that provides a databse session per request"""
    with Session(engine) as s:
        yield s