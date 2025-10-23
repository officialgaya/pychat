class Client:
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.socket = None

    def connect(self):
        import socket
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))

    def send_message(self, message):
        if self.socket:
            self.socket.sendall(message.encode('utf-8'))

    def receive_message(self):
        if self.socket:
            response = self.socket.recv(1024)
            return response.decode('utf-8')

    def close(self):
        if self.socket:
            self.socket.close()