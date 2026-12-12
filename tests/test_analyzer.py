import csv
import tempfile
import unittest
from pathlib import Path

from src.analyzer import load_data, analyze, generate_report


class InfraMindTests(unittest.TestCase):

    def create_csv(self, rows):
        temp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False, newline=""
        )
        writer = csv.DictWriter(
            temp,
            fieldnames=[
                "timestamp", "hostname",
                "cpu_percent", "ram_percent", "storage_percent"
            ]
        )
        writer.writeheader()
        writer.writerows(rows)
        temp.close()
        self.addCleanup(Path(temp.name).unlink, missing_ok=True)
        return temp.name

    def test_normal_data(self):
        path = self.create_csv([{
            "timestamp": "2026-12-12 08:00",
            "hostname": "SRV-01",
            "cpu_percent": 40,
            "ram_percent": 50,
            "storage_percent": 60,
        }])
        records = load_data(path)
        hosts, findings = analyze(records)
        self.assertEqual(len(hosts), 1)
        self.assertEqual(len(findings), 0)

    def test_anomaly_detection(self):
        path = self.create_csv([{
            "timestamp": "2026-12-12 08:00",
            "hostname": "SRV-DB-01",
            "cpu_percent": 95,
            "ram_percent": 90,
            "storage_percent": 99,
        }])
        records = load_data(path)
        hosts, findings = analyze(records)
        self.assertEqual(len(findings), 3)
        self.assertEqual(
            [f["severity"] for f in findings],
            ["CRITICAL", "WARNING", "CRITICAL"]
        )

    def test_invalid_percentage(self):
        path = self.create_csv([{
            "timestamp": "2026-12-12 08:00",
            "hostname": "SRV-01",
            "cpu_percent": 120,
            "ram_percent": 50,
            "storage_percent": 60,
        }])
        with self.assertRaises(ValueError):
            load_data(path)

    def test_empty_dataset(self):
        path = self.create_csv([])
        with self.assertRaises(ValueError):
            load_data(path)

    def test_report_generation(self):
        path = self.create_csv([{
            "timestamp": "2026-12-12 08:00",
            "hostname": "SRV-01",
            "cpu_percent": 95,
            "ram_percent": 50,
            "storage_percent": 60,
        }])
        records = load_data(path)
        hosts, findings = analyze(records)

        with tempfile.TemporaryDirectory() as temp_dir:
            report = Path(temp_dir) / "report.md"
            generate_report(records, hosts, findings, report)
            self.assertTrue(report.exists())
            self.assertIn("Infrastructure Health Report",
                          report.read_text())

if __name__ == "__main__":
    unittest.main(verbosity=2)
