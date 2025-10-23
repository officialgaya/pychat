import unittest
from src.client.client import Client

class TestClient(unittest.TestCase):

    def setUp(self):
        self.client = Client()

    def test_connect(self):
        result = self.client.connect('localhost', 12345)
        self.assertTrue(result)

    def test_send_message(self):
        self.client.connect('localhost', 12345)
        response = self.client.send_message('Hello, Server!')
        self.assertEqual(response, 'Message sent: Hello, Server!')

    def test_receive_message(self):
        self.client.connect('localhost', 12345)
        self.client.send_message('Hello, Server!')
        message = self.client.receive_message()
        self.assertEqual(message, 'Hello, Client!')

if __name__ == '__main__':
    unittest.main()