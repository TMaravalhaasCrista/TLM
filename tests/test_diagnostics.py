import unittest
from tlm.diagnostics import report


class DiagnosticsTests(unittest.TestCase):
    def test_exact_fields(self):
        self.assertEqual(set(report()), {"python", "os", "planned_locales"})

    def test_nonempty_platform(self):
        data = report()
        self.assertTrue(data["python"])
        self.assertTrue(data["os"])

    def test_planned_languages(self):
        self.assertEqual(report()["planned_locales"], ["pt-PT", "en"])
