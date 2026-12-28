-- CA, panier moyen et nombre de paiements par mois
SELECT
    TO_CHAR(payment_date, 'YYYY-MM') AS mois,
    SUM(amount) AS ca,
    ROUND(AVG(amount), 2) AS panier_moyen,
    COUNT(*) AS nb_paiements
FROM payment
GROUP BY 1
ORDER BY 1;
