-- Films loués qui rapportent peu (locations avec paiement enregistré uniquement)
SELECT f.title, SUM(p.amount) AS revenu,
       COUNT(DISTINCT r.rental_id) AS nb_locations_payees,
       ROUND(SUM(p.amount) / COUNT(DISTINCT r.rental_id), 2) AS revenu_par_location
FROM payment p
JOIN rental r ON r.rental_id = p.rental_id
JOIN inventory i ON i.inventory_id = r.inventory_id
JOIN film f ON f.film_id = i.film_id
GROUP BY f.film_id, f.title
ORDER BY revenu, nb_locations_payees DESC, f.title
LIMIT 10;
