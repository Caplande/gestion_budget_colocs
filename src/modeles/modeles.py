from sqlalchemy import (
    create_engine, Column, Integer, String, Numeric, Date, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()
engine = None

class Colocataire(Base):
    __tablename__ = 'colocataires'
    id = Column(Integer, primary_key=True)
    nom = Column(String, nullable=False)
    email = Column(String)

    partages = relationship("Partage", back_populates="colocataire")


class Categorie(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    nom = Column(String, nullable=False)

    operations = relationship("Operation", back_populates="categorie")


class Operation(Base):
    __tablename__ = 'operations'
    id = Column(Integer, primary_key=True)
    code = Column(String, nullable=False, unique=True)  # ex: OI_12
    date = Column(Date, nullable=False)
    description = Column(String)
    montant = Column(Numeric(10, 2), nullable=False)
    categorie_id = Column(Integer, ForeignKey('categories.id'))

    categorie = relationship("Categorie", back_populates="operations")
    partages = relationship("Partage", back_populates="operation")


class Partage(Base):
    __tablename__ = 'partages'
    id = Column(Integer, primary_key=True)
    operation_id = Column(Integer, ForeignKey('operations.id'), nullable=False)
    colocataire_id = Column(Integer, ForeignKey('colocataires.id'), nullable=False)
    part = Column(Numeric(10, 2), nullable=False)

    operation = relationship("Operation", back_populates="partages")
    colocataire = relationship("Colocataire", back_populates="partages")

class Compte(Base):
    __tablename__ = "comptes"

    id = Column(Integer, primary_key=True)
    code = Column(String, nullable=False)
    libelle = Column(String, nullable=False)
    type = Column(String, nullable=True)

def creer_tables():
    # ---- Configuration de la base de données ----
    DATABASE_URL = "postgresql+psycopg2://postgres:PO1357po@localhost:5432/bdd?client_encoding=utf8"
    global engine
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)

    # Session pour manipuler les données
    # Session = sessionmaker(bind=engine)
    # session = Session()



