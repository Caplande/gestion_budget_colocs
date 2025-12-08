from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from src.modeles.modeles import Compte   # ou ton modèle

def lire_table(table_cls):
    DATABASE_URL = "postgresql+psycopg2://yvonp@localhost:5432/bdd"

    engine = create_engine(DATABASE_URL, future=True)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Lire toute la table Compte
    table = session.execute(select(table_cls)).scalars().all()

    for c in table:
        print(c.id, c.code, c.libelle, c.type)
