import socket
import threading
import argparse
from typing import List


class Server:
    def __init__(self, host: str = '127.0.0.1', port: int = 5000):
        self.host = host
        self.port = port
        self.server_socket: socket.socket | None = None
        self.clients: List[socket.socket] = []
        self._clients_lock = threading.Lock()
        self._running = threading.Event()

    def start(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # allow quick restart
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self._running.set()
        print(f'Server started on {self.host}:{self.port}')

        accept_thread = threading.Thread(target=self.accept_clients, daemon=True)
        accept_thread.start()

        try:
            # keep main thread alive until interrupted
            while self._running.is_set():
                self._running.wait(timeout=1.0)
        except KeyboardInterrupt:
            print('KeyboardInterrupt received, stopping server...')
            self.stop()

    def accept_clients(self):
        assert self.server_socket is not None
        while self._running.is_set():
            try:
                client_socket, addr = self.server_socket.accept()
            except OSError:
                break  # socket closed
            print(f'Client connected from {addr}')
            with self._clients_lock:
                self.clients.append(client_socket)
            t = threading.Thread(target=self.handle_client, args=(client_socket,), daemon=True)
            t.start()

    def handle_client(self, client_socket: socket.socket):
        try:
            while True:
                try:
                    data = client_socket.recv(1024)
                except ConnectionResetError:
                    break
                if not data:
                    break
                try:
                    message = data.decode('utf-8')
                except UnicodeDecodeError:
                    message = data.decode('utf-8', errors='replace')
                print(f'Message received: {message}')
                self.broadcast(message, client_socket)
        finally:
            with self._clients_lock:
                if client_socket in self.clients:
                    self.clients.remove(client_socket)
            try:
                client_socket.close()
            except OSError:
                pass
            print('Client disconnected')

    def broadcast(self, message: str, sender_socket: socket.socket):
        to_remove: List[socket.socket] = []
        encoded = message.encode('utf-8')
        with self._clients_lock:
            targets = list(self.clients)
        for client in targets:
            if client is sender_socket:
                continue
            try:
                client.sendall(encoded)
            except (BrokenPipeError, ConnectionResetError, OSError):
                to_remove.append(client)
        if to_remove:
            with self._clients_lock:
                for c in to_remove:
                    if c in self.clients:
                        self.clients.remove(c)
                    try:
                        c.close()
                    except OSError:
                        pass

    def stop(self):
        self._running.clear()
        if self.server_socket:
            try:
                self.server_socket.close()
            except OSError:
                pass
            self.server_socket = None
        with self._clients_lock:
            for c in list(self.clients):
                try:
                    c.close()
                except OSError:
                    pass
            self.clients.clear()
        print('Server stopped')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Simple chat server')
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=5000)
    args = parser.parse_args()

    server = Server(host=args.host, port=args.port)
    server.start()