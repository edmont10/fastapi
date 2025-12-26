import os
from sqlalchemy import create_engine
from sqlalchemy.orm.session import sessionmaker
from sqlalchemy.ext.declarative import declarative_base 



database_name = "movies.sqlite"
base_dir = os.path.dirname(os.path.realpath(__file__))
database_url = f"sqlite:///{os.path.join(base_dir,database_name)}"

engine = create_engine(database_url, echo= True)

session_local = sessionmaker(bind = engine)

Base = declarative_base()

# Dependencia para obtener la sesión de la DB
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

