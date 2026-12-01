import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import wastewatch


class WasteWatchTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.temp_dir.name) / "reports.csv"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_report_and_auto_id(self):
        first = wastewatch.add_report("Asha", "Main Gate", "Litter", "Plastic wrappers near gate", "High", self.csv_path)
        second = wastewatch.add_report("Ravi", "Block B", "Overflowing bin", "Public bin is full", "Low", self.csv_path)
        self.assertEqual(first.report_id, "WW-0001")
        self.assertEqual(second.report_id, "WW-0002")
        self.assertEqual(len(wastewatch.load_reports(self.csv_path)), 2)

    def test_search_and_status_filter(self):
        wastewatch.add_report("Asha", "Main Gate", "Litter", "Plastic wrappers near gate", "High", self.csv_path)
        self.assertEqual(len(wastewatch.find_reports("gate", path=self.csv_path)), 1)
        self.assertEqual(len(wastewatch.find_reports(status="Resolved", path=self.csv_path)), 0)

    def test_update_status(self):
        item = wastewatch.add_report("Asha", "Main Gate", "Litter", "Plastic wrappers near gate", "High", self.csv_path)
        self.assertTrue(wastewatch.update_report_status(item.report_id, "In Progress", self.csv_path))
        self.assertEqual(wastewatch.load_reports(self.csv_path)[0].status, "In Progress")

    def test_invalid_input_rejected(self):
        with self.assertRaises(ValueError):
            wastewatch.add_report("A", "Main Gate", "Litter", "Plastic wrappers near gate", "High", self.csv_path)

    def test_summary_counts(self):
        wastewatch.add_report("Asha", "Main Gate", "Litter", "Plastic wrappers near gate", "High", self.csv_path)
        result = wastewatch.build_summary(self.csv_path)
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["high_priority_open"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
