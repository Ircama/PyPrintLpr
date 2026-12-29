import unittest
from unittest.mock import Mock, patch

from pyprintlpr.client import LprClient


class LprClientProtocolSelectionTests(unittest.TestCase):
    def setUp(self):
        self.client = LprClient("printer", port=1515)
        self.client.sock = Mock()

    def test_non_standard_port_defaults_to_raw(self):
        with patch.object(self.client, "_print_lpr") as print_lpr:
            self.client.send(b"data")

        self.client.sock.sendall.assert_called_once_with(b"data")
        print_lpr.assert_not_called()

    def test_force_lpr_uses_lpr_framing_on_non_standard_port(self):
        self.client.force_lpr = True
        with patch.object(self.client, "_print_lpr") as print_lpr:
            self.client.send(b"data")

        print_lpr.assert_called_once_with(b"data")
        self.client.sock.sendall.assert_not_called()


if __name__ == "__main__":
    unittest.main()
