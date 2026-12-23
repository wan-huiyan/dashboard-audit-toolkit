# Recorded run: plain request

One run, 23 December 2026, Claude Sonnet, on a copy of `sample-dashboard` without the
tests or the worked example. The agent was told only to check the dashboard before it goes to a client, and to use no skill.
The report is unedited, except that the closing line naming a local folder is removed.

---

**Not ready to show the client.** Two of the six numbers on the page are wrong.

| On the page | Shows | What the data says | Fix |
|---|---|---|---|
| Total customers | 1,240 | **1,187** | The 1,240 is typed into `template.html`, so rerunning never updates it. Calculate it from the database. |
| Active customers, last 30 days | 1,077 | **330** ordered in those 30 days | The query counts everyone who hasn't unsubscribed, with no date filter. Count customers who ordered in the period (306 if you also leave out unsubscribed ones). |

A client could catch the second one, because 415 orders can't come from 1,077 active customers. If 1,077 is the figure you want, rename it "Subscribed customers" instead.

**Settle these before sending**
- **The data is made up.** `app.py` generates it randomly and calls it synthetic, but the page doesn't say so. For a demo, label it on the page. If the client expects their own figures, don't show this.
- **The date is fixed at 1 Dec 2026**, 22 days ago. "Last 30 days" means 2 Nov to 1 Dec, and rerunning won't move it because the date is written into the code.

**Worth a label change**
- "Customers who ordered more than once: 683" covers all orders since 5 June, but sits under 30-day figures. Add "since 5 June". For the last 30 days it would be 73.

**What checks out**
- Revenue (£27,161.42), orders (415) and average order value (£65.45) match the database.
- The saved `dashboard.html` matches what the current code and database produce.

I didn't open the page in a browser, so layout and appearance are unchecked. The HTML has no styling, so expect a very plain page.

I changed nothing in the dashboard folder. When you apply the fixes, note that running `app.py` rebuilds `shop.db` from random data, so any real data put in that file would be erased.
