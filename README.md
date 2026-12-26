<h1 align="center"><img src="docs/readme/banner.svg" width="100%" alt="Dashboard Audit Toolkit"/></h1>

<p align="center">
  <img src="docs/readme/how-it-works.svg" width="720" alt="A small film. A koala with a coffee stands beside a shop dashboard with six numbers. It picks up a pencil and sends each number back to the database. Four come back right. Total customers, 1,240, was typed in by hand, and the database counts 1,187: wrong number. Active customers, last 30 days, 1,077, is everyone not unsubscribed, and only 330 customers ordered: wrong label. Last, one table lists element, source, claimed, actual and verdict, with the two wrong rows first. The koala changes nothing on the dashboard."/>
  <br/><sub>A drawn story of <a href="#the-check">the made-up sample shop below</a>. Both mistakes were planted, and a plain request found them too.</sub>
</p>

<p align="center">
  <a href="https://github.com/wan-huiyan/dashboard-audit-toolkit/releases"><img src="https://img.shields.io/github/v/release/wan-huiyan/dashboard-audit-toolkit" alt="GitHub release"/></a>
  <a href="https://github.com/wan-huiyan/dashboard-audit-toolkit/actions/workflows/test.yml"><img src="https://github.com/wan-huiyan/dashboard-audit-toolkit/actions/workflows/test.yml/badge.svg" alt="tests"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/wan-huiyan/dashboard-audit-toolkit" alt="license"/></a>
  <a href="https://github.com/wan-huiyan/dashboard-audit-toolkit/commits"><img src="https://img.shields.io/github/last-commit/wan-huiyan/dashboard-audit-toolkit" alt="last commit"/></a>
  <a href="https://claude.com/claude-code"><img src="https://img.shields.io/badge/Claude_Code-plugin-orange" alt="Claude Code plugin"/></a>
</p>

> **Check a dashboard's numbers before a client sees it.** For analysts and small data teams. One Claude Code
> skill traces every number and label on a dashboard to its source, finds the ones somebody typed in by hand,
> and returns one table: **element, source, claimed, actual, verdict**.

## The check

[examples/sample-dashboard](examples/sample-dashboard/) is a small shop dashboard
over synthetic data with two faults in it:

<p align="center">
  <img src="docs/readme/sample-dashboard.svg" width="720" alt="The real sample page, plain black text on white: revenue, orders, average order value, total customers 1,240, active customers in the last 30 days 1,077, and repeat customers 683. A red marker goes over 1,240: typed in by hand, the database has 1,187. Then it goes over the label Active customers, last 30 days: it counts everyone not unsubscribed, and 330 ordered in those 30 days."/>
  <br/><sub>The real page. The red marks and notes were added for this picture.</sub>
</p>

| Element | Source | Claimed | Actual | Verdict |
|---|---|---|---|---|
| Total customers | typed in | 1,240 | 1,187 | WRONG NUMBER |
| Active customers, last 30 days | query | 1,077 | 330 ordered in the last 30 days (the query counts everyone not unsubscribed) | WRONG LABEL |

The other four tiles are correct, and the tests confirm the faults and the four
correct numbers.

**One recorded run with the skill found both faults**
([report](examples/runs/with-the-skill.md)). **So did one run of a plain "check this
dashboard before I show it to a client"** ([report](examples/runs/plain-request.md)).
On a page this small the skill gives you a row for every element and the queries to
re-run, not a better catch rate. Whether it finds more on a large dashboard has not
been tested. See [examples/worked-example.md](examples/worked-example.md) to try it.

<img src="docs/readme/cat-walk.svg" width="100%" alt=""/>

## Install

```bash
/plugin marketplace add wan-huiyan/dashboard-audit-toolkit
/plugin install whole-dashboard-factcheck-via-parallel-cluster-agents@wan-huiyan-dashboard-audit-toolkit
```

<details><summary>Or copy the skill folder</summary>

```bash
git clone --depth 1 https://github.com/wan-huiyan/dashboard-audit-toolkit.git /tmp/dashboard-audit-toolkit
mkdir -p ~/.claude/skills && cp -R /tmp/dashboard-audit-toolkit/plugins/whole-dashboard-factcheck-via-parallel-cluster-agents ~/.claude/skills/whole-dashboard-factcheck-via-parallel-cluster-agents
```

</details>

<img src="docs/readme/cat-walk.svg" width="100%" alt=""/>

## Use

- "Check the numbers on this dashboard before I show it to a client."
- "Do a whole dashboard audit."
- "What does this KPI actually count?"

It needs the page's code and read access to the data behind it. It reports; it
changes nothing unless you ask.

<img src="docs/readme/cat-walk.svg" width="100%" alt=""/>

## Coming from version 1

There were four plugins. There is now one, under the longest of the old names so
that its installs keep working. If you installed one of the other three, uninstall it and install the one above.

<details><summary>Where each of the four went</summary>

| Old plugin | Now |
|---|---|
| `whole-dashboard-factcheck-via-parallel-cluster-agents` | the skill; the parallel method is [references/cluster-audit.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/cluster-audit.md) |
| `template-hardcoded-literal-vs-existing-payload` | [references/typed-in-numbers.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/typed-in-numbers.md) |
| `dashboard-metric-label-vs-sql-definition` | [references/label-vs-sql.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/label-vs-sql.md) |
| `gh-squash-merge-closes-only-one-issue` | not a dashboard skill; retired, and [agent-traffic-control](https://github.com/wan-huiyan/agent-traffic-control/blob/main/docs/MOVED.md) lists what replaced it |

</details>

History: [CHANGELOG.md](CHANGELOG.md). Licence: [MIT](LICENSE).
