# -*- coding: utf-8 -*-
"""
inspect_tables_safe.py
Inspecte les tables PostgreSQL et affiche :
- Colonnes, type, nullable, valeur par défaut
- Clés primaires
- Clés étrangères
Compatible Windows, sans accents
"""

import psycopg2

# ---- Config de connexion ----
DBNAME = "bdd"
USER = "postgres"
PASSWORD = "PO1357po"
HOST = "localhost"
PORT = 5432

try:
    # Connexion
    conn = psycopg2.connect(
        dbname=DBNAME,
        user=USER,
        password=PASSWORD,
        host=HOST,
        port=PORT
    )
    cur = conn.cursor()

    # Liste des tables publiques
    cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public';")
    tables = cur.fetchall()
    print("Tables existantes:", [t[0] for t in tables])

    for table_name_tuple in tables:
        table_name = table_name_tuple[0]
        print(f"\nStructure de la table '{table_name}':")

        # Colonnes
        cur.execute("""
            SELECT column_name, data_type, is_nullable, column_default
            FROM information_schema.columns
            WHERE table_name = %s
        """, (table_name,))
        columns = cur.fetchall()
        for col in columns:
            # Encode/Decode pour eviter les erreurs avec accents
            try:
                col_name = col[0].encode('latin1').decode('utf-8')
            except UnicodeDecodeError:
                col_name = col[0]
            print(f"  - {col_name} | type: {col[1]} | nullable: {col[2]} | default: {col[3]}")

        # Clés primaires
        cur.execute("""
            SELECT kcu.column_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu
              ON tc.constraint_name = kcu.constraint_name
             AND tc.table_schema = kcu.table_schema
            WHERE tc.table_name = %s AND tc.constraint_type = 'PRIMARY KEY';
        """, (table_name,))
        pk_cols = [c[0] for c in cur.fetchall()]
        print(f"  Clés primaires: {pk_cols}")

        # Clés étrangères
        cur.execute("""
            SELECT kcu.column_name, ccu.table_name AS foreign_table, ccu.column_name AS foreign_column
            FROM information_schema.table_constraints AS tc
            JOIN information_schema.key_column_usage AS kcu
              ON tc.constraint_name = kcu.constraint_name
             AND tc.table_schema = kcu.table_schema
            JOIN information_schema.constraint_column_usage AS ccu
              ON ccu.constraint_name = tc.constraint_name
            WHERE tc.table_name = %s AND tc.constraint_type = 'FOREIGN KEY';
        """, (table_name,))
        fks = cur.fetchall()
        for fk in fks:
            print(f"  Clé étrangère: {fk[0]} -> {fk[1]}({fk[2]})")

    cur.close()
    conn.close()

except Exception as e:
    print("Erreur lors de la connexion ou de l'inspection :", e)
