---
name: whole-dashboard-factcheck-via-parallel-cluster-agents
description: |
  Check every number and label on a data dashboard against the database before a
  client or leader sees it, and find the values somebody typed in by hand. Output
  is one table: element, source, claimed, actual, verdict. Use when the user says
  "check the numbers on this dashboard", "review this dashboard / site / app",
  "fact-check the numbers", "make sure the copy lands for X audience" or "do a
  whole dashboard audit"; when a page shows a different number from the query or
  payload behind it; when a KPI label does not match its SQL; or when someone asks
  what a metric "means", pushes back on a definition, or wants to "explain this
  dashboard to a client" in a tooltip, email or methodology note. For 6 or more
  pages it splits the work across parallel agents.
author: wan-huiyan + Claude Code
version: 2.0.0
date: 2026-12-23
---

# Check a dashboard's numbers

The output is one table. Report only; change nothing unless asked.

| Element | Source | Claimed | Actual | Verdict |
|---|---|---|---|---|

## Steps

**1. Find what feeds the page.** The template or component, the code that fills
it, the queries, and the database or cached payload. Ask for read access if you do
not have it.

**2. List every number and every label on the page**, not only the headline ones.
One row each.

**3. Trace each to its source** and write which it is:

- `query`: computed by SQL you can point to
- `payload`: read from a stored result
- `typed in`: a literal in the template or code
- `computed`: arithmetic in application code

A typed-in number gets checked even when it looks plausible.

**4. Get the actual value yourself.** Run the query. Do not copy the value the
page shows, or a comment about it.

**5. Read the SQL behind each label.** State what it counts: the aggregation, the
table, the whole `WHERE` clause and any toggle that changes it. Then ask what a
reader would take the label to mean. If those differ, also query what the label
claims, and put both numbers in the row.

**6. Give a verdict.**

| Verdict | When |
|---|---|
| OK | the number matches and the label says what the query counts |
| WRONG NUMBER | the page and the source disagree |
| WRONG LABEL | the number matches its query, but the label says something else |
| TYPED IN | right today, but typed in, so it will drift |
| CANNOT CHECK | no access, or no source found. Never report it as OK |

Put the wrong rows first. Under the table, give the query used for each row so
someone else can re-run it, and say what you did not check.

## When there is more to do

- A number typed into the page while the data is right:
  [references/typed-in-numbers.md](references/typed-in-numbers.md)
- A KPI definition is disputed, or you are writing one:
  [references/label-vs-sql.md](references/label-vs-sql.md)
- Six or more pages, or a language review for named audiences:
  [references/cluster-audit.md](references/cluster-audit.md)
