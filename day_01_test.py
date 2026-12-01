import unittest
import day_01 as day

DAY = "01"
test_data = day.read_text_file(f"{DAY}_test.txt")

class TestMethods(unittest.TestCase):

    def test_1(self):

        expected = 186276

        result = day.part_1(test_data)

        self.assertEqual(result, expected)

    def test_2(self):

        expected = 193050

        result = day.part_2(test_data)

        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()