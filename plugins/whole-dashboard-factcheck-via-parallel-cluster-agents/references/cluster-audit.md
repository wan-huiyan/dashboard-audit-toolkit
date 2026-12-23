# Large dashboards (6 or more pages): parallel cluster agents

Split the check in SKILL.md across a few agents, and add a language review.

## Problem

User wants confidence that a whole live product is honest with its data and lands with its audiences before a leadership review / client demo / Phase 2 handover. Asking page-by-page synchronously takes hours; asking a single agent to cover 14 pages produces shallow output and runs out of context. A naive "review this dashboard" prompt produces a generic-sounding bullet list that misses the load-bearing problems (wrong numbers, broken anchors, jargon leaks).

The right shape is: split by audience-purpose into 3–4 page-clusters, dispatch one research subagent per cluster with explicit data-source access + output schema, then synthesize one deliverable.

## Context / Trigger Conditions

Use when ALL of:

1. The product has **6+ user-facing pages/routes/screens** backed by a queryable data source (BigQuery, Postgres, JSON cache, payload table). Single-page reviews use simpler skills.
2. The audit needs to span **both** correctness ("the numbers match the database") AND **fit** ("the copy lands for these specific audiences"). Either alone is a different skill.
3. There's a **stated voice/persona** anchor: `PRODUCT.md`, brand guidelines, audience brief. Without one, the language portion has no ground truth.
4. The deliverable is a **report-only first**, not "fix everything immediately" — let the user triage.
5. You have **non-trivial data access** (BQ project, DB read-replica, payload table) so subagents can probe live values, not just reason about templates.

NOT for: single-page polish (use `client-readiness-pass-on-rendered-html`), plan/requirements docs (use `document-review`), adversarial debate on a design (use `agent-review-panel`), single-metric semantics (`dashboard-metric-label-vs-sql-definition`).

## Solution

### Step 1: Discover the surface area

```sh
# Map every user-facing route + the data sources behind them
grep -nE "@app\.route|@bp\.route" <app-entry>.py | head -40
ls <templates-dir>/*.html | wc -l
grep -nE "FROM \`|cached_payload\(" <app-entry>.py | head -30
```

Also identify:
- The **payload / cache table** that templates read from (e.g. `dashboard.dashboard_payloads_v1`)
- The **source-of-truth tables** that the payload is derived from
- The **freshness model** (cron bake? live query? mixed?)
- The **PRODUCT.md** equivalent (read it; do not skip)

### Step 2: Cluster the pages by audience-purpose (3–4 clusters)

Don't cluster by URL prefix. Cluster by **what each page is for**. Typical splits for a data dashboard:

- **A — Headline / executive surfaces** (overview, monitor, drivers, top-of-funnel). Read by leadership skim; loaded with KPIs that exec will quote.
- **B — Operational / action surfaces** (worklists, action lists, queues, pipeline health). Read by daily users (analysts, ops); contain cohort sizes that will be exported and acted on.
- **C — Library / methodology / explorer** (drilldown, signals, methods, findings, per-row explorer). Highest jargon density; rigor-proof surface. Read by analysts + power users.

Three is usually enough; four if the surface is large. More clusters means thinner per-page coverage.

### Step 3: Dispatch one subagent per cluster — same prompt template

Each subagent gets a **self-contained** prompt with these blocks:

```
1. CONTEXT — product purpose + audiences (from PRODUCT.md verbatim)
2. DATA ACCESS — DB project name, payload table FQN, source tables, query examples
3. FILES — exact paths to templates + route handlers + payload accessor
4. PAGES IN SCOPE — list (don't let the agent guess)
5. PER-PAGE TASKS:
   a. Fact-check rendered numbers — catalog every number, classify as
      payload-derived / hardcoded / mock-data; for top 5–8 headline numbers
      re-derive from raw source tables and compare
   b. Language audit — jargon, caveats, headline framing, action verbs,
      em-dashes, terminology consistency — for BOTH stated audiences
   c. Per-page verdict (Ready / Needs fact-check / Needs language polish / Both) + top 3 fixes
6. OUTPUT FORMAT — Markdown:
   per-page: ### header → Numbers table → Language table → Verdict block
   end-of-cluster: cross-cluster themes
7. CONSTRAINTS — query budget cap, time-box (15–20 min), DO NOT EDIT FILES
```

The diagnostic table schema is the load-bearing part:

```
| Element | Source | Claimed | Actual (BQ) | Verdict |
|---------|--------|---------|-------------|---------|
| ...     | payload-derived / hardcoded / mock-data / route-computed | what page renders | what BQ says | ✅ / ⚠️ / ❌ |
```

This format makes mismatches scannable + makes "what to fix first" mechanical.

Dispatch in **a single Agent tool call with multiple invocations** so they run truly in parallel, not sequentially.

### Step 4: Synthesize the report

Single markdown deliverable, conventional path: `docs/reviews/<YYYY-MM-DD>_<product>_factcheck_language_audit.md`. Structure:

```markdown
# <Product> fact-check + language audit — <date>

**Scope / Method / Audiences** — 3 short paragraphs.

## TL;DR — what to fix first

### P0 — fact-check (numbers wrong on the page)
| # | Page | Element | Claimed | Actual | Severity |

### P0 — language (jargon the audience sees)
| # | Page | Current | Why it bites | Suggestion |

### P0 — IA / structural
| # | Issue | Recommendation |

## Per-page detail
### /<route1>
  Numbers / Language / Verdict
### /<route2>
  ...

## Cross-cutting themes
- ...

## What's solid (worth saying)
- ...

## Suggested fix-order if a single PR is cut from this audit
1. ...

## Reproducibility — SQL probes used
```sql ...
```
```

The "What's solid" section matters: it prevents the report from reading as pure complaint and gives the user a credibility anchor for the negative finds.

### Step 5: Audit → issues → fix bundles flow

If the user asks "file these and start fixing":

1. **Ship the audit doc as PR-1 (report-only, docs label).** Lands fast, nothing breaks.
2. **File one GitHub issue per P0 item.** Apply ≥1 standard label at creation (per the project's labeling convention). Title each issue so the symptom is grep-able from the dashboard ("[P0] /actions first tile shows a typed-in total; the query gives another").
3. **Bundle fixes into 2–4 PRs**, NOT one mega-PR and NOT N mini-PRs:
   - Bundle by *kind*: "wiring fixes", "jargon cleanup", "copy edits" — each PR has a coherent review story
   - Each fix PR closes its bundle of issues; format as one keyword per issue (`Closes #X. Closes #Y.`) — a comma list closes only the first
4. **Merge each PR as CI lands**; rebase the next branch off updated main. The audit doc PR is the spine; fix PRs are spokes.
5. **Tracker entry** captures the whole arc (audit + N fix PRs + N issues) under one tracker key — saves future-you reconstructing the timeline.

## Verification

The audit's value is verifiable post-hoc:

- **For each P0 fact-check item**: BQ probe in the report should reproduce the "Actual" column today.
- **For each fact-check fix PR**: byte-grep the deployed build tarball (per `deploy-from-stale-worktree-silent-rollback` Step 2) for the fingerprint string from the fix.
- **For each language fix**: the literal string from the audit's "Suggestion" column should appear in the deployed build.
- **Cluster coverage**: sum of pages-audited across cluster reports should equal the surface area discovered in Step 1. Any page silently missing means a cluster split was wrong.

## Notes

- **Cluster size matters.** 3 clusters × ~5 pages each is the sweet spot for a 14-page dashboard. 4 clusters × 3-4 pages works for 12-16 pages. 5+ clusters means each agent has too thin a brief and the cross-cluster synthesis becomes a coordination problem.

- **Subagent prompts MUST include the output schema.** A natural-language "audit this for numbers and language" produces unstructured prose that doesn't synthesize cleanly. The Element / Source / Claimed / Actual / Verdict table is the synthesis-enabler.

- **Don't dispatch a 4th "synthesize across clusters" subagent.** Synthesis benefits from knowing the user's voice + product priorities; it's a main-context task, not a delegate-able one. The 3 cluster agents do the data-lifting; the main agent does the editorial judgment.

- **Always include a "What's solid" section.** Pure-negative reports erode trust in the audit's calibration. Naming what works ("baked KPIs match BQ exactly", "diagnostics floor logic correct", "AI Insights numbers are arithmetically right — only the labels are wrong") makes the negative finds credible.

- **The other references:** [typed-in-numbers.md](typed-in-numbers.md) for a number the page types in while the data says otherwise; [label-vs-sql.md](label-vs-sql.md) for a label that does not match its query.

- **Related skills outside this toolkit:**
  - `client-readiness-pass-on-rendered-html` — for single-page sanitize-for-client work (different shape; use that one for single-page client polish)
  - `overnight-review-client-delivery` (in [`wan-huiyan/overnight-workflows`](https://github.com/wan-huiyan/overnight-workflows)) — autonomous overnight version when the client deliverable already exists and needs polish, not when you're auditing a live product
  - `deploy-from-stale-worktree-silent-rollback` — when shipping the fix bundles to production

- **The audit doc itself is reusable** as the source-of-truth for follow-up work. Reference it in tracker entries, in fix-PR bodies, in handoff docs. Keep it editable: add a "Status update" footnote at the top after each fix PR merges so future readers see what's closed vs open.

- **AI-generated content (LLM narrative blocks, generated insights) is the highest fact-check risk.** The numbers usually compute correctly; the labels and mechanism descriptions are where hallucination lands. Always include LLM-generated payloads in the audit even if they live on pages outside their immediate route (e.g. `ai_insights_cards` baked into a separate payload but rendered on /overview).

## References

- [typed-in-numbers.md](typed-in-numbers.md)
- [label-vs-sql.md](label-vs-sql.md)
- [`wan-huiyan/overnight-workflows`](https://github.com/wan-huiyan/overnight-workflows) — autonomous overnight versions of polish (`overnight-review-client-delivery`) and ah-ha discovery (`overnight-insight-discovery`)
