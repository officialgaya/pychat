# Simple Chat Application

This is a simple chat application built in Python. It consists of a server and client that communicate over a network, allowing multiple clients to connect and chat with each other.

## Project Structure

```
simple-chat
├── src
│   ├── __main__.py          # Entry point for the application
│   ├── server
│   │   ├── __init__.py      # Server package initialization
│   │   └── server.py        # Server functionality
│   ├── client
│   │   ├── __init__.py      # Client package initialization
│   │   └── client.py        # Client functionality
│   └── common
│       ├── __init__.py      # Common package initialization
│       └── utils.py         # Utility functions
├── tests
│   ├── test_server.py       # Unit tests for server
│   └── test_client.py       # Unit tests for client
├── requirements.txt          # Project dependencies
├── pyproject.toml           # Project configuration
├── .gitignore                # Git ignore file
├── LICENSE                   # Licensing information
└── README.md                 # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd simple-chat
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the chat application, you can start the server and then connect clients to it.

1. Start the server:
   ```
   python -m src
   ```

2. Connect a client:
   ```
   python -m src.client.client
   ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.