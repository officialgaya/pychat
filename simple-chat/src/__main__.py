import sys
from server.server import Server
from client.client import Client

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m simple-chat [server|client]")
        sys.exit(1)

    mode = sys.argv[1]

    if mode == "server":
        server = Server()
        server.start()
    elif mode == "client":
        client = Client()
        client.connect()
    else:
        print("Invalid mode. Please choose 'server' or 'client'.")
        sys.exit(1)

if __name__ == "__main__":
    main()