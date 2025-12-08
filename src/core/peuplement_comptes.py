# -*- coding: utf-8 -*-

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.modeles.modeles import Compte  # adapte si nom différent

# ------------------------------------------------------------
# 1. Connexion à la base
# ------------------------------------------------------------
# REMPLACEZ 'VOTRE_MDP_ACTUEL' par le mot de passe réel de l'utilisateur postgres
# DATABASE_URL = "postgresql+psycopg2://postgres:PO1357po@localhost:5432/bdd"
DATABASE_URL = "postgresql+psycopg2://localhost/bdd"

engine = create_engine(DATABASE_URL, echo=False, future=True)
Session = sessionmaker(bind=engine)
session = Session()

# ------------------------------------------------------------
# 2. Données de nomenclature PCG
# ------------------------------------------------------------
comptes_pcg = [
    # Comptes bancaires (classe 5)
    {"id": 1, "code": "5120", "libelle": "Banque - Compte courant", "type": "actif"},
    {"id": 2, "code": "5121", "libelle": "Banque - Compte commun", "type": "actif"},
    {"id": 3, "code": "5300", "libelle": "Caisse", "type": "actif"},

    # Charges (classe 6)
    {"id": 10, "code": "6061", "libelle": "Fournitures non stockables (alimentation)", "type": "dépense"},
    {"id": 11, "code": "6063", "libelle": "Eau", "type": "dépense"},
    {"id": 12, "code": "6064", "libelle": "Électricité", "type": "dépense"},
    {"id": 13, "code": "6068", "libelle": "Internet / Téléphone", "type": "dépense"},
    {"id": 14, "code": "6132", "libelle": "Loyer", "type": "dépense"},
    {"id": 15, "code": "6152", "libelle": "Entretien et réparations", "type": "dépense"},
    {"id": 16, "code": "6160", "libelle": "Assurances habitation", "type": "dépense"},
    {"id": 17, "code": "6251", "libelle": "Voyages et déplacements", "type": "dépense"},
    {"id": 18, "code": "6281", "libelle": "Frais postaux et bancaires", "type": "dépense"},
    {"id": 19, "code": "6230", "libelle": "Abonnements / services / streaming", "type": "dépense"},
    {"id": 20, "code": "6065", "libelle": "Carburant / transport", "type": "dépense"},
    {"id": 21, "code": "6067", "libelle": "Produits d’entretien", "type": "dépense"},
    {"id": 22, "code": "6060", "libelle": "Achat de matériel", "type": "dépense"},
    {"id": 23, "code": "6155", "libelle": "Réparations véhicules", "type": "dépense"},

    # Produits (classe 7)
    {"id": 30, "code": "7010", "libelle": "Prestations diverses", "type": "revenu"},
    {"id": 31, "code": "7060", "libelle": "Participation / Remboursement coloc", "type": "revenu"},
    {"id": 32, "code": "7085", "libelle": "Remboursement de charges", "type": "revenu"},
    {"id": 33, "code": "7550", "libelle": "Dons reçus", "type": "revenu"},
    {"id": 34, "code": "7910", "libelle": "Transferts de charges", "type": "revenu"},
    {"id": 35, "code": "7061", "libelle": "Remboursements divers (ex: billets avion)", "type": "revenu"},
    {"id": 36, "code": "7020", "libelle": "Revenus exceptionnels", "type": "revenu"},
]

# ------------------------------------------------------------
# 3. Insertion
# ------------------------------------------------------------
try:
    for data in comptes_pcg:
        # éviter les doublons (si script relancé)
        existe = session.query(Compte).filter_by(code=data["code"]).first()
        if not existe:
            session.add(Compte(**data))

    session.commit()
    print("✔ Table 'compte' peuplée avec succès.")

except Exception as e:
    session.rollback()
    print("❌ Erreur :", e)

finally:
    session.close()
