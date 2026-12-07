import socket


# Start one TCP service on this computer. Port 0 asks the OS for a free port.
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind(("127.0.0.1", 0))
    address = server.getsockname()
    server.listen()
    server.settimeout(2)

    # A successful connection tells us that the lab port is listening.
    with socket.create_connection(address, timeout=2) as client:
        connection, _ = server.accept()
        with connection:
            connection.settimeout(2)
            connection.sendall(b"Service: workshop demo\n")

        # Read the demo banner to see what the service reveals to a client.
        with client.makefile("r", encoding="utf-8") as response:
            banner = response.readline().strip()

        print(f"Open TCP port: {address[0]}:{address[1]}")
        print(banner)
