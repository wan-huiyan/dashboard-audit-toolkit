"""The sample dashboard holds exactly the two faults the README says it does."""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples/sample-dashboard"

spec = importlib.util.spec_from_file_location("sample_app", SAMPLE / "app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


def shown(page: str) -> dict:
    pairs = re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", page)
    return {label: float(value.lstrip("£").replace(",", "")) for label, value in pairs}


class SampleDashboard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = app.build_database(Path(tmp.name) / "shop.db")
        self.addCleanup(self.db.close)
        self.page = app.render(app.values(self.db))

    def count(self, sql):
        return self.db.execute(sql).fetchone()[0]

    def test_committed_page_is_what_the_code_renders(self):
        self.assertEqual((SAMPLE / "dashboard.html").read_text(), self.page)

    def test_fault_one_total_customers_is_typed_in_and_wrong(self):
        self.assertIn("<dd>1,240</dd>", (SAMPLE / "template.html").read_text())
        self.assertEqual(self.count("SELECT COUNT(*) FROM customers"), 1187)

    def test_fault_two_active_customers_is_not_about_activity(self):
        claimed = shown(self.page)["Active customers, last 30 days"]
        ordered = self.count("SELECT COUNT(DISTINCT customer_id) FROM orders "
                             "WHERE order_date > date('2026-12-01', '-30 days')")
        self.assertEqual(claimed, self.count("SELECT COUNT(*) FROM customers WHERE unsubscribed = 0"))
        self.assertEqual((claimed, ordered), (1077, 330))

    def test_other_tiles_are_right(self):
        recent = "FROM orders WHERE order_date > date('2026-12-01', '-30 days')"
        values = shown(self.page)
        self.assertEqual(values["Orders, last 30 days"], self.count(f"SELECT COUNT(*) {recent}"))
        self.assertAlmostEqual(values["Revenue, last 30 days"], self.count(f"SELECT SUM(amount) {recent}"), 2)
        self.assertAlmostEqual(values["Average order value, last 30 days"],
                               self.count(f"SELECT AVG(amount) {recent}"), 2)
        self.assertEqual(values["Customers who ordered more than once"], self.count(
            "SELECT COUNT(*) FROM (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) > 1)"))

    def test_sample_folder_does_not_give_the_answers_away(self):
        for path in (SAMPLE / "app.py", SAMPLE / "template.html"):
            self.assertNotRegex(path.read_text().lower(), r"plant|fault|wrong|mislead|typed")


if __name__ == "__main__":
    unittest.main()
