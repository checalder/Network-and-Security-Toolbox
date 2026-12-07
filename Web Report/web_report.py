import socket

import nmap


# Start one TCP listener on localhost. Port 0 asks the OS for a free port.
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
    listener.bind(("127.0.0.1", 0))
    listener.listen()
    host, port = listener.getsockname()

    # Ask Nmap to check only the port opened by this script.
    # A TCP connect scan uses a normal connection to check whether it is open.
    scanner = nmap.PortScanner()
    scanner.scan(host, str(port), arguments="-sT -Pn -n")

    if host not in scanner.all_hosts() or not scanner[host].has_tcp(port):
        raise SystemExit("Nmap returned no result for the demo port.")

    state = scanner[host]["tcp"][port]["state"]
    print(f"{host}:{port}/tcp is {state}")
