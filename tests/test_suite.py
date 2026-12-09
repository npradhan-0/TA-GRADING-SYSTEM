import unittest

# Import test classes
from test_load_roster import test_load_roster
from test_extract_unique_items import test_extract_unique_items
from test_remove_overlapping_items import test_remove_overlapping_items
from test_grade_submission import test_grade_submission
from test_create_html_report import test_create_html_report
from test_process_submissions_and_generate_reports import test_process_submissions_and_generate_reports
from test_create_index_html import test_create_index_html
from test_create_tarball import test_create_tarball


def suite():
    test_suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    test_suite.addTests(loader.loadTestsFromTestCase(test_load_roster))
    test_suite.addTests(loader.loadTestsFromTestCase(test_extract_unique_items))
    test_suite.addTests(loader.loadTestsFromTestCase(test_remove_overlapping_items))
    test_suite.addTests(loader.loadTestsFromTestCase(test_grade_submission))
    test_suite.addTests(loader.loadTestsFromTestCase(test_create_html_report))
    test_suite.addTests(loader.loadTestsFromTestCase(test_process_submissions_and_generate_reports))
    test_suite.addTests(loader.loadTestsFromTestCase(test_create_index_html))
    test_suite.addTests(loader.loadTestsFromTestCase(test_create_tarball))
    return test_suite

if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())
