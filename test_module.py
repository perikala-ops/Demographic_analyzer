# test_module.py
import unittest
import demographic_data_analyzer

class DemographicAnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.results = demographic_data_analyzer.calculate_demographic_data(print_data=False)

    def test_race_count(self):
        # Example: Check if 'White' appears in race_count
        self.assertIn('White', self.results['race_count'].index)

    def test_average_age_men(self):
        # Check if average age of men matches expected value
        self.assertAlmostEqual(self.results['average_age_men'], 39.4, places=1)

    def test_min_work_hours(self):
        self.assertEqual(self.results['min_work_hours'], 1)

    def test_highest_earning_country(self):
        self.assertEqual(self.results['highest_earning_country'], 'Iran')

    def test_top_IN_occupation(self):
        self.assertEqual(self.results['top_IN_occupation'], 'Prof-specialty')

if __name__ == "__main__":
    unittest.main()
