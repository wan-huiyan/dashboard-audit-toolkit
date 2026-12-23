# Recorded run: with the skill

One run, 23 December 2026, Claude Sonnet, on a copy of `sample-dashboard` without the
tests or the worked example. The agent was told to read the skill, follow it, and check the dashboard before it goes to a client.
The report is unedited, except that the closing line naming a local folder is removed.

---

**Not ready for the client.** "Total customers" is wrong, and "Active customers, last 30 days" is mislabelled. Also, `app.py` says the data is synthetic (randomly generated), so none of these figures should be shown as a real shop's results.

| Element | Source | Claimed | Actual | Verdict |
|---|---|---|---|---|
| Total customers | typed in (`template.html`) | 1,240 | 1,187 | **WRONG NUMBER**: 53 too high. No query produces it, and I found no source for 1,240. |
| Active customers, last 30 days | query | 1,077 | 1,077 not unsubscribed, at any time. **330** ordered in the last 30 days. | **WRONG LABEL**: the query has no date filter and doesn't look at activity. 415 orders can't come from 1,077 ordering customers. |
| Data as of | typed in (`TODAY` in `app.py`) | 2026-12-01 | latest order is 2026-12-01 | **TYPED IN**: it won't move when data changes, and it also sets the 30-day window. |
| Revenue, last 30 days | query | £27,161.42 | 27,161.42 | OK |
| Orders, last 30 days | query | 415 | 415 | OK |
| Average order value, last 30 days | query | £65.45 | 65.45 | OK |
| Customers who ordered more than once | query | 683 | 683 | OK, but it covers all orders since 2026-06-05. For the last 30 days it is 73. |
| £ currency sign | typed in (template) | £ | no currency recorded | CANNOT CHECK |

**Before showing it**
1. Replace the typed 1,240 with a query for the customer count (1,187).
2. For "Active customers", either rename it to something like "Subscribed customers" and drop "last 30 days", or keep the label and count recent buyers (330). If "active" should exclude unsubscribed people, that count is 306.
3. Add "since June 2026" or similar to the repeat-customer label, since it sits among 30-day figures.
4. Say which period you mean. Today is 23 December, but "last 30 days" here means 2 November to 1 December.

"OK" means the page matches `shop.db`. It doesn't mean the data reflects real trading.

**Queries to re-run** (against `shop.db`)
```sql
-- Total customers
SELECT COUNT(*) FROM customers;
-- Active customers: what the page counts, then what the label suggests
SELECT COUNT(*) FROM customers WHERE unsubscribed = 0;
SELECT COUNT(DISTINCT customer_id) FROM orders WHERE order_date > date('2026-12-01','-30 days');
-- the same, excluding unsubscribed (306)
SELECT COUNT(DISTINCT o.customer_id) FROM orders o JOIN customers c ON c.id = o.customer_id
 WHERE o.order_date > date('2026-12-01','-30 days') AND c.unsubscribed = 0;
-- Data as of
SELECT MAX(order_date) FROM orders;
-- Revenue, orders, average order value
SELECT ROUND(SUM(amount),2), COUNT(*), ROUND(AVG(amount),2) FROM orders
 WHERE order_date > date('2026-12-01','-30 days');
-- Repeat customers: all time (683), then last 30 days (73)
SELECT COUNT(*) FROM (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) > 1);
SELECT COUNT(*) FROM (SELECT customer_id FROM orders WHERE order_date > date('2026-12-01','-30 days')
 GROUP BY customer_id HAVING COUNT(*) > 1);
```

**Not checked**
- Whether `shop.db` matches any real source system.
- Whether revenue is before or after tax and refunds. The orders table has no columns for either.
- How the page looks in a browser. I read the HTML source only.

I changed nothing in the dashboard folder and opened the database read-only. Don't run `app.py` to re-check, because it overwrites `shop.db` and `dashboard.html`.
