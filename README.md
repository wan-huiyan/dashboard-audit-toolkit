# Check a dashboard's numbers before a client sees it

[![license](https://img.shields.io/github/license/wan-huiyan/dashboard-audit-toolkit)](LICENSE) [![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-orange)](https://claude.com/claude-code)

For analysts and small data teams. One Claude Code skill that traces every number
and label on a dashboard to its source, finds the ones somebody typed in by hand,
and returns one table: **element, source, claimed, actual, verdict**.

## The check

[examples/sample-dashboard](examples/sample-dashboard/) is a small shop dashboard
over synthetic data with two faults in it:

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

## Install

```bash
/plugin marketplace add wan-huiyan/dashboard-audit-toolkit
/plugin install whole-dashboard-factcheck-via-parallel-cluster-agents@wan-huiyan-dashboard-audit-toolkit
```

Or copy the skill folder:

```bash
git clone --depth 1 https://github.com/wan-huiyan/dashboard-audit-toolkit.git /tmp/dashboard-audit-toolkit
mkdir -p ~/.claude/skills && cp -R /tmp/dashboard-audit-toolkit/plugins/whole-dashboard-factcheck-via-parallel-cluster-agents ~/.claude/skills/whole-dashboard-factcheck-via-parallel-cluster-agents
```

## Use

- "Check the numbers on this dashboard before I show it to a client."
- "Do a whole dashboard audit."
- "What does this KPI actually count?"

It needs the page's code and read access to the data behind it. It reports; it
changes nothing unless you ask.

## Coming from version 1

There were four plugins. There is now one, under the longest of the old names so
that its installs keep working.

| Old plugin | Now |
|---|---|
| `whole-dashboard-factcheck-via-parallel-cluster-agents` | the skill; the parallel method is [references/cluster-audit.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/cluster-audit.md) |
| `template-hardcoded-literal-vs-existing-payload` | [references/typed-in-numbers.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/typed-in-numbers.md) |
| `dashboard-metric-label-vs-sql-definition` | [references/label-vs-sql.md](plugins/whole-dashboard-factcheck-via-parallel-cluster-agents/references/label-vs-sql.md) |
| `gh-squash-merge-closes-only-one-issue` | not a dashboard skill; it is in [agent-traffic-control](https://github.com/wan-huiyan/agent-traffic-control) |

If you installed one of the other three, uninstall it and install the one above.

History: [CHANGELOG.md](CHANGELOG.md). Licence: [MIT](LICENSE).
