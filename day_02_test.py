import unittest
import day_02 as day

DAY = "02"
test_data = day.read_text_file(f"{DAY}_test.txt")

class TestMethods(unittest.TestCase):

    def test_part1_1(self):

        expected = 16

        result = day.part_1(test_data[0])

        self.assertEqual(result, expected)

    def test_part1_2(self):

        expected =  11

        result = day.part_1(test_data[1])

        self.assertEqual(result, expected)

    def test_part1_3(self):

        expected = 30

        result = day.part_1(test_data[2])

        self.assertEqual(result, expected)

    def test_part1_4(self):

        expected = 35

        result = day.part_1(test_data[3])

        self.assertEqual(result, expected)

    def test_part2_1(self):

        expected = 32

        result = day.part_2(test_data[4])

        self.assertEqual(result, expected)

    def test_part2_2(self):

        expected =  33

        result = day.part_2(test_data[5])

        self.assertEqual(result, expected)

    def test_part2_3(self):

        expected = 55

        result = day.part_2(test_data[6])

        self.assertEqual(result, expected)

    def test_part2_4(self):

        expected = 103

        result = day.part_2(test_data[7])

        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()