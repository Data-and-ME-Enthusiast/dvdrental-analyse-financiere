# DVD Rental : tableau de bord financier (SQL et Python)

Analyse du chiffre d’affaires d’une chaîne de location de DVD à deux magasins, avec PostgreSQL et Python.

## Questions métier
1. Comment évoluent le CA, le panier moyen et le nombre de paiements par mois ?
2. Comment se comparent les deux magasins ?
3. Quelles catégories génèrent le revenu, et avec quelle part cumulée ?
4. Quels films sont les plus et les moins rentables ?
5. Comment automatiser le rapport Excel ?

## Résultats clés
- **CA total :** 61 312,04 (devise non précisée par la base).
- **Magasins :** quasi à égalité (30 628,91 et 30 683,13).
- **Catégories :** Sports est en tête avec 7,98 % du CA ; le revenu est peu concentré.
- **Film le plus rentable :** *Telegraph Voyage* (215,75).

![Revenu par catégorie](images/revenu_par_categorie.png)

## Choix et limites
- Un paiement est rattaché au magasin **propriétaire de l’exemplaire loué** (`payment → rental → inventory`).
- Les dates de `payment` (2007) ne concordent pas avec celles de `rental` (2005-2006). La tendance mensuelle est à lire avec prudence ; février et mai semblent partiels.
- Le classement des films peu rentables ne porte que sur les locations ayant un paiement enregistré.

## Installation
1. Téléchargez la base d’exemple DVD Rental (non incluse dans ce dépôt).
2. Restaurez-la :
   ```bash
   createdb -U postgres dvdrental
   pg_restore -U postgres -d dvdrental dvdrental.tar
   ```
3. Installez les dépendances et lancez le rapport :
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows : .venv\Scripts\activate
   pip install -r requirements.txt
   python src/rapport.py
   ```

La connexion se règle avec les variables `PGUSER`, `PGPASSWORD`, `PGHOST`, `PGPORT` et `PGDATABASE`. Sans `PGPASSWORD`, le mot de passe est demandé. Le classeur est créé dans `outputs/`.

## Structure
```
sql/        une requête par question
src/        rapport.py : exécution, export Excel, graphiques
images/     visuel du README
```

## Compétences
SQL(Jointures, agrégations, CTE, fonctions de fenêtrage), pandas, SQLAlchemy, psycopg2, openpyxl, matplotlib, postgresql.
