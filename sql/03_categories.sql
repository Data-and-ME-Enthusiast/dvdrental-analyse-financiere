-- Classement des catégories et part cumulée (fonctions de fenêtrage)
WITH revenu_par_categorie AS (
    SELECT c.name AS categorie, SUM(p.amount) AS revenu_total
    FROM payment p
    JOIN rental r ON r.rental_id = p.rental_id
    JOIN inventory i ON i.inventory_id = r.inventory_id
    JOIN film_category fc ON fc.film_id = i.film_id
    JOIN category c ON c.category_id = fc.category_id
    GROUP BY c.name
)
SELECT
    categorie,
    revenu_total,
    ROW_NUMBER() OVER (ORDER BY revenu_total DESC, categorie) AS rang,
    ROUND(100 * revenu_total / SUM(revenu_total) OVER (), 2) AS part_pct,
    ROUND(100 * SUM(revenu_total) OVER (
              ORDER BY revenu_total DESC, categorie
              ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
          ) / SUM(revenu_total) OVER (), 2) AS part_cumulee_pct
FROM revenu_par_categorie
ORDER BY rang;
