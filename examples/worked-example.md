# Worked example on the sample dashboard

**The answer key, filled in by the author, who put the two faults there.** For what
an agent actually reported, see the two recorded runs:
[with the skill](runs/with-the-skill.md) and [a plain request](runs/plain-request.md).

The page is [sample-dashboard/dashboard.html](sample-dashboard/dashboard.html),
data is synthetic, "today" is 2026-12-01.

| Element | Source | Claimed | Actual | Verdict |
|---|---|---|---|---|
| Total customers | typed in (`template.html`) | 1,240 | 1,187 | WRONG NUMBER |
| Active customers, last 30 days | query: `COUNT(*) FROM customers WHERE unsubscribed = 0` | 1,077 | 1,077 by its query; 330 ordered in the last 30 days | WRONG LABEL |
| Revenue, last 30 days | query | £27,161.42 | £27,161.42 | OK |
| Orders, last 30 days | query | 415 | 415 | OK |
| Average order value, last 30 days | query | £65.45 | £65.45 | OK |
| Customers who ordered more than once | query (all time) | 683 | 683 | OK |

## Try it yourself

Copy the sample somewhere without this file or the tests, then ask Claude to check
it with the skill installed:

```bash
cp -R examples/sample-dashboard /tmp/shop && python3 /tmp/shop/app.py
cd /tmp/shop && claude
> Check the numbers on dashboard.html before I show it to a client.
```
