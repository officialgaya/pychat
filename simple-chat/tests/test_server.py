import unittest
from src.server.server import Server

class TestServer(unittest.TestCase):

    def setUp(self):
        self.server = Server()

    def test_start(self):
        self.server.start()
        self.assertTrue(self.server.is_running)

    def test_stop(self):
        self.server.start()
        self.server.stop()
        self.assertFalse(self.server.is_running)

    def test_handle_client(self):
        # Assuming handle_client method returns a response
        response = self.server.handle_client("Test client")
        self.assertEqual(response, "Client connected: Test client")

if __name__ == '__main__':
    unittest.main()