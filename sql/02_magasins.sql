-- Un paiement est rattaché au magasin qui possède l'exemplaire loué
SELECT
    'Magasin ' || i.store_id AS magasin,
    SUM(p.amount) AS ca_total,
    COUNT(p.payment_id) AS nb_paiements,
    COUNT(DISTINCT p.customer_id) AS nb_clients_uniques,
    ROUND(AVG(p.amount), 2) AS panier_moyen
FROM payment p
JOIN rental r ON r.rental_id = p.rental_id
JOIN inventory i ON i.inventory_id = r.inventory_id
GROUP BY i.store_id
ORDER BY i.store_id;
