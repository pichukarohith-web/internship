-- Q1. Top 5 funds by AUM
SELECT f.scheme_name, p.aum_crore FROM fact_performance p
JOIN dim_fund f USING (amfi_code) ORDER BY p.aum_crore DESC LIMIT 5;

-- Q2. Average NAV per month for each fund
SELECT n.amfi_code, d.year, d.month, ROUND(AVG(n.nav), 2) AS avg_nav
FROM fact_nav n JOIN dim_date d USING (date_key)
GROUP BY n.amfi_code, d.year, d.month;

-- Q3. SIP year-on-year growth (a part year will look low)
WITH s AS (
  SELECT d.year, SUM(t.amount_inr) AS total
  FROM fact_transactions t JOIN dim_date d USING (date_key)
  WHERE t.transaction_type = 'SIP' GROUP BY d.year)
SELECT c.year, c.total, ROUND(100.0 * (c.total - p.total) / p.total, 2) AS yoy_pct
FROM s c LEFT JOIN s p ON p.year = c.year - 1 ORDER BY c.year;

-- Q4. Transactions by state
SELECT state, COUNT(*) AS txns, SUM(amount_inr) AS amount
FROM fact_transactions GROUP BY state ORDER BY amount DESC;

-- Q5. Funds with expense ratio below 1%
SELECT f.scheme_name, p.expense_ratio_pct FROM fact_performance p
JOIN dim_fund f USING (amfi_code)
WHERE p.expense_ratio_pct < 1 ORDER BY p.expense_ratio_pct;

-- Q6. Top 5 funds by 3-year return
SELECT f.scheme_name, p.return_3yr_pct FROM fact_performance p
JOIN dim_fund f USING (amfi_code) ORDER BY p.return_3yr_pct DESC LIMIT 5;

-- Q7. Amount and count by transaction type
SELECT transaction_type, COUNT(*) AS txns, SUM(amount_inr) AS amount
FROM fact_transactions GROUP BY transaction_type;

-- Q8. Net inflow per month
SELECT d.year, d.month,
       SUM(CASE WHEN t.transaction_type = 'Redemption' THEN -t.amount_inr
                ELSE t.amount_inr END) AS net_inflow
FROM fact_transactions t JOIN dim_date d USING (date_key)
GROUP BY d.year, d.month ORDER BY d.year, d.month;

-- Q9. KYC status breakdown
SELECT kyc_status, COUNT(DISTINCT investor_id) AS investors, COUNT(*) AS txns
FROM fact_transactions GROUP BY kyc_status;

-- Q10. Latest AUM by fund house
SELECT fund_house, aum_crore, date_key FROM fact_aum
WHERE date_key = (SELECT MAX(date_key) FROM fact_aum) ORDER BY aum_crore DESC;
