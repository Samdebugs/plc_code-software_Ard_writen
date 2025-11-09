import unittest
from src.plc_control import PLCControl

class TestPLCControl(unittest.TestCase):

    def setUp(self):
        self.plc_control = PLCControl()

    def test_initialization(self):
        self.assertIsNotNone(self.plc_control)

    def test_start_communication(self):
        result = self.plc_control.start_communication()
        self.assertTrue(result)

    def test_stop_communication(self):
        self.plc_control.start_communication()
        result = self.plc_control.stop_communication()
        self.assertTrue(result)

    def test_error_handling(self):
        with self.assertRaises(Exception):
            self.plc_control.handle_error("Test error")

if __name__ == '__main__':
    unittest.main()