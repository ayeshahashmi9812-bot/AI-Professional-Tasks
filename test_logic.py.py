import unittest

def check_ai_status(score):
    if score > 0.5:
        return "Active"
    return "Inactive"

class MyTest(unittest.TestCase):
    def test_logic(self):
        self.assertEqual(check_ai_status(0.8), "Active")

if __name__ == "__main__":
    unittest.main()