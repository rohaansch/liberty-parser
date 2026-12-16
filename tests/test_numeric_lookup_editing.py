import unittest
from liberty_parser.parser import LP


class NumericLookupEditingTest(unittest.TestCase):
    def setUp(self):
        parsed = LP('library (demo) { cell (x) { '
                    'index_1 ("1.0e+03, +2.5E-02"); '
                    'values ("+1.2e+02, -3E-2", "0.1, .25"); } }')
        self.cell = parsed.navigate_single("library", "cell:x")

    def test_set_vals_handles_signed_exponents(self):
        self.cell.set_vals("index_1", [3, 4])
        self.assertEqual(self.cell.navigate_single("index_1").get_val(), "3, 4")

    def test_set_matrix_preserves_quotes_and_rows(self):
        self.cell.set_LU_matrix("values", [[5, 6], [7, 8]])
        self.assertEqual(self.cell.navigate_single("values").get_val(), '5, 6", "7, 8')
