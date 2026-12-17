import unittest
import pandas as pd
from collector import validate_records

class CollectorTests(unittest.TestCase):
    def test_normalizes_email_and_accepts_valid_row(self):
        df = pd.DataFrame([{"record_id":"1","name":"A","email":"A@EXAMPLE.COM","source":"form","collected_at":"2026-01-01"}])
        clean, issues, metrics = validate_records(df)
        self.assertEqual(clean.iloc[0]["email"], "a@example.com")
        self.assertEqual(metrics["valid"], 1)

    def test_duplicate_and_invalid_rows_are_flagged(self):
        df = pd.DataFrame([
            {"record_id":"1","name":"A","email":"a@example.com","source":"form","collected_at":"2026-01-01"},
            {"record_id":"1","name":"B","email":"bad","source":"","collected_at":""}
        ])
        clean, issues, metrics = validate_records(df)
        self.assertEqual(metrics["invalid"], 1)
        self.assertIn("duplicate_record_id", issues.iloc[1]["issues"])
        self.assertEqual(metrics["duplicates"], 1)

if __name__ == "__main__":
    unittest.main()
