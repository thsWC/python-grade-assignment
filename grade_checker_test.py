import unittest
from grade_calculator import calculate_percentage, assign_grade, is_passing

class TestGradeCalculator(unittest.TestCase):

    # --- Tests for calculate_percentage ---
    def test_calculate_percentage_standard(self):
        self.assertAlmostEqual(calculate_percentage(40, 50), 80.0, places=1)

    def test_calculate_percentage_decimal(self):
        self.assertAlmostEqual(calculate_percentage(17, 20), 85.0, places=1)

    def test_calculate_percentage_zero(self):
        self.assertAlmostEqual(calculate_percentage(0, 100), 0.0, places=1)

    # --- Tests for assign_grade ---
    def test_assign_grade_A(self):
        self.assertEqual(assign_grade(95.0), 'A')
        self.assertEqual(assign_grade(90.0), 'A')

    def test_assign_grade_B(self):
        self.assertEqual(assign_grade(85.0), 'B')

    def test_assign_grade_C(self):
        self.assertEqual(assign_grade(75.0), 'C')

    def test_assign_grade_D(self):
        self.assertEqual(assign_grade(62.0), 'D')

    def test_assign_grade_F(self):
        self.assertEqual(assign_grade(45.0), 'F')

    # --- Tests for is_passing ---
    def test_is_passing_true(self):
        for grade in ['A', 'B', 'C', 'D']:
            self.assertTrue(is_passing(grade), f"Grade {grade} should pass.")

    def test_is_passing_false(self):
        self.assertFalse(is_passing('F'))

if __name__ == '__main__':
    unittest.main()
