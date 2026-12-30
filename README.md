# SocketSphere

A simple real-time, multi-client chat application built with Python socket programming and multithreading.

SocketSphere demonstrates how a server can accept multiple TCP client connections and relay messages between connected clients. It uses Python's built-in `socket` and `threading` modules.

## Features

- TCP client-server communication.
- Multiple clients can connect to the same server.
- Messages from one client are broadcast to the other connected clients.
- Each client connection is handled in a separate thread.
- A background thread receives incoming messages on the client.
- Basic handling of disconnected or reset client connections.
- No third-party Python packages are required.

## Project Structure

```text
SocketSphere/
├── client.py       # Connects to the server, sends and receives messages
├── server.py       # Accepts clients and broadcasts messages
└── README.md       # Project documentation
```

## Requirements

- Python 3.8 or later.
- A terminal or command prompt.

The project uses only Python's standard library.

## How It Works

1. The server creates a TCP socket and listens on `localhost` at port `5000`.
2. A client connects to the server using the same host and port.
3. The server accepts each connection and starts a separate thread to handle that client.
4. When a client sends a message, the server receives it and forwards it to every other connected client.
5. Each client runs a background receiving thread so incoming messages can be displayed while the user types.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/SocketSphere.git
cd SocketSphere
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Start the server

In the project directory, run:

```bash
python server.py
```

You should see:

```text
Waiting for people to connect...
```

Keep the server terminal running.

### 3. Start the clients

Open a separate terminal window for each client and run:

```bash
python client.py
```

Start at least two clients to test message broadcasting. Type a message in one client terminal; the other connected clients should receive it.

## Current Configuration and Limitations

- **Host:** `localhost`
- **Port:** `5000`
- The current implementation is configured for connections from the same computer because it binds and connects to `localhost`.
- Messages are broadcast to all connected clients except the sender.
- The current code does not implement user accounts, usernames, private messaging, message history, a graphical interface, or end-to-end encryption.
- Communication is not encrypted. Do not use this implementation to transmit sensitive information over an untrusted network.
- This is a learning/demo project, not a production-ready chat service.

## Technologies Used

- **Python** — application language
- **Socket Programming** — TCP communication between clients and server
- **Multithreading** — concurrent client handling and background message reception

## Possible Future Improvements

The following are ideas for future versions and are not included in the current code:

- Add usernames and identify each sender in the chat.
- Add private one-to-one messaging.
- Build a graphical user interface.
- Add secure transport and user authentication.
- Support configurable host and port settings.
- Add graceful shutdown and improved connection management.

## License

No license has been specified. Add a license file if you want to define how others may use, modify, and distribute this project.

## Author

**YOUR NAME**

Replace this placeholder with your name and, if desired, links to your GitHub and LinkedIn profiles.
