-- Les 10 films les plus rentables
SELECT f.title, SUM(p.amount) AS revenu, f.film_id
FROM payment p
JOIN rental r ON r.rental_id = p.rental_id
JOIN inventory i ON i.inventory_id = r.inventory_id
JOIN film f ON f.film_id = i.film_id
GROUP BY f.film_id, f.title
ORDER BY revenu DESC, f.title
LIMIT 10;
