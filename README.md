# SocketSphere 💬

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Networking](https://img.shields.io/badge/Networking-TCP-orange)
![Multithreading](https://img.shields.io/badge/Concept-Multithreading-purple)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

**SocketSphere** is a real-time, multi-client chat application developed using Python socket programming and multithreading. It allows multiple clients to connect to a central server and exchange messages through TCP connections.

The project demonstrates fundamental concepts of computer networking, client-server architecture, socket communication, and concurrent programming in Python.

---

## 🚀 Features

- **Multi-Client Communication:** Supports multiple clients connecting to a central server.
- **Real-Time Messaging:** Messages are delivered to other connected clients.
- **TCP Socket Programming:** Uses TCP for reliable client-server communication.
- **Multithreading:** Handles multiple client connections concurrently.
- **Message Broadcasting:** Broadcasts messages to all connected clients except the sender.
- **Connection Handling:** Includes basic handling of disconnected clients.
- **Lightweight Implementation:** Uses Python's built-in libraries without requiring external dependencies.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Socket | Network communication |
| TCP/IP | Client-server communication |
| Threading | Concurrent client handling |

---

## 📁 Project Structure

```text
SocketSphere/
│
├── client.py       # Client-side application
├── server.py       # Server-side application
├── README.md       # Project documentation
├── LICENSE         # MIT License
└── .gitignore      # Git ignored files
```

---

## 🏗️ Architecture

SocketSphere follows a client-server architecture where multiple clients connect to a central server.

```text
       CLIENT 1          CLIENT 2
           |                 |
           |                 |
           +--------+--------+
                    |
               TCP SOCKET
                    |
               CHAT SERVER
                    |
             MESSAGE BROADCAST
                    |
          Other Connected Clients
```

### How It Works

1. The server creates a TCP socket and listens for incoming connections.
2. Clients connect to the server using the configured host and port.
3. The server accepts incoming connections.
4. Each client connection is handled using a separate thread.
5. When a client sends a message, the server receives and broadcasts it to other connected clients.
6. Clients receive incoming messages through background threads.

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.8 or later
- Basic knowledge of Python and networking
- Terminal or command prompt

### Step 1: Clone the Repository

```bash
git clone https://github.com/harshitt486/SocketSphere.git
```

### Step 2: Navigate to the Project Directory

```bash
cd SocketSphere
```

### Step 3: Start the Server

```bash
python server.py
```

The server will start listening for incoming client connections.

### Step 4: Start the Clients

Open separate terminal windows and execute:

```bash
python client.py
```

Run the client command in multiple terminals to connect multiple clients.

### Step 5: Test Communication

- Connect at least two clients.
- Send a message from one client.
- Verify that other connected clients receive the message.

---

## 🧪 Testing

The application can be tested using multiple terminal windows.

| Test Case | Expected Result |
|---|---|
| Start server | Server starts listening |
| Connect first client | Client connects successfully |
| Connect multiple clients | Multiple connections are accepted |
| Send a message | Other connected clients receive it |
| Disconnect a client | Basic disconnection handling is triggered |

---

## ⚠️ Current Limitations

- The current implementation uses `localhost`, so it is configured for communication on the same computer.
- No user authentication or account management.
- No private one-to-one messaging.
- No graphical user interface.
- No message history or persistent storage.
- Communication is not encrypted.

This project is intended for learning and demonstration purposes, not production use.

---

## 🔮 Future Improvements

Possible enhancements for future versions:

- Graphical user interface using Tkinter.
- Usernames and individual user identification.
- Private messaging between clients.
- End-to-end secure communication.
- Message history and database integration.
- Configurable network host and port.
- Improved connection management.

---

## 📚 Learning Outcomes

Through this project, the following concepts are demonstrated:

- Python socket programming.
- TCP client-server communication.
- Multithreading and concurrency.
- Handling multiple client connections.
- Message broadcasting.
- Basic network programming concepts.

---

## 📄 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Harshit Tiwari**

- GitHub: [@harshitt486](https://github.com/harshitt486)
- LinkedIn: [Connect with me]([https://www.linkedin.com/](https://linkedin.com/in/harshit-tiwari-8206b1329))

---

⭐ If you find this project useful, consider giving it a star!

**SocketSphere — Connecting People Through Python.**
