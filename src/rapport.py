"""Exécute les requêtes de sql/ et produit un rapport Excel et des graphiques."""
import os
from getpass import getpass
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "outputs"
# fichier SQL : (type Excel, titre)
RAPPORTS = {
    "01_ca_mensuel": (LineChart, "CA mensuel"),
    "02_magasins": (BarChart, "CA par magasin"),
    "03_categories": (BarChart, "Revenu par catégorie"),
    "04_top_films": (BarChart, "Top 10 des films"),
    "05_films_peu_rentables": (BarChart, "Films peu rentables"),
}


def connexion():
    return create_engine(URL.create(
        "postgresql+psycopg2",
        username=os.getenv("PGUSER", "postgres"),
        password=os.getenv("PGPASSWORD") or getpass("Mot de passe PostgreSQL : "),
        host=os.getenv("PGHOST", "localhost"),
        port=int(os.getenv("PGPORT", "5432")),
        database=os.getenv("PGDATABASE", "dvdrental"),
    ))


def mettre_en_forme(ws, classe, titre):
    for cellule in ws[1]:
        cellule.fill = PatternFill("solid", start_color="1F4E78")
        cellule.font = Font(color="FFFFFF", bold=True)
        cellule.alignment = Alignment(horizontal="center")
    for colonne in ws.columns:
        largeur = max(len(str(c.value or "")) for c in colonne)
        ws.column_dimensions[colonne[0].column_letter].width = largeur + 4
    ws.freeze_panes = "A2"

    # Convention des requêtes : colonne A = libellé, colonne B = valeur
    graphique = classe()
    graphique.title = titre
    graphique.add_data(Reference(ws, min_col=2, min_row=1, max_row=ws.max_row),
                       titles_from_data=True)
    graphique.set_categories(Reference(ws, min_col=1, min_row=2, max_row=ws.max_row))
    graphique.x_axis.delete = False
    graphique.y_axis.delete = False
    graphique.legend = None
    graphique.width = 22
    ws.add_chart(graphique, "G2")


def main():
    SORTIE.mkdir(exist_ok=True)
    with connexion().connect() as cx:
        donnees = {
            nom: pd.read_sql_query(
                text((RACINE / "sql" / f"{nom}.sql").read_text(encoding="utf-8")), cx)
            for nom in RAPPORTS
        }

    fichier = SORTIE / "rapport_financier.xlsx"
    with pd.ExcelWriter(fichier, engine="openpyxl") as writer:
        for nom, (classe, titre) in RAPPORTS.items():
            donnees[nom].to_excel(writer, sheet_name=nom, index=False)
            mettre_en_forme(writer.sheets[nom], classe, titre)

    cat = donnees["03_categories"]
    plt.figure(figsize=(10, 5))
    plt.barh(cat.categorie[::-1], cat.revenu_total[::-1].astype(float), color="#1F4E78")
    plt.title("Revenu par catégorie")
    plt.tight_layout()
    plt.savefig(RACINE / "images" / "revenu_par_categorie.png", dpi=150)
    print(f"Rapport généré : {fichier}")


if __name__ == "__main__":
    main()
