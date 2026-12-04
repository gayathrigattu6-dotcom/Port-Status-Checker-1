"""
Port Status Checker
Checks TCP port status on the local computer only (127.0.0.1).
Use this utility only on systems you own or are authorized to test.
"""

import socket


def check_port(host, port, timeout=1.0):
    """Return Open, Closed, or Filtered/No response for one TCP port."""
    if host not in ("127.0.0.1", "localhost"):
        raise ValueError("For this learning project, target must be localhost.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))

    if result == 0:
        return "Open"
    if result in (socket.timeout,):
        return "Filtered / No response"
    return "Closed"


def scan_ports(start_port, end_port):
    """Check a user-selected range of local TCP ports."""
    if not (1 <= start_port <= end_port <= 65535):
        raise ValueError("Enter a valid range from 1 to 65535.")

    host = "127.0.0.1"
    print("\nPORT STATUS CHECKER")
    print("-" * 43)
    print(f"Target : {host} (this computer)")
    print(f"Range  : {start_port}-{end_port}")
    print("-" * 43)
    print(f"{'PORT':<12}{'STATUS'}")
    print("-" * 43)

    for port in range(start_port, end_port + 1):
        status = check_port(host, port)
        print(f"{port:<12}{status}")

    print("-" * 43)
    print("Scan completed.")


if __name__ == "__main__":
    try:
        first = int(input("Enter starting port (1-65535): "))
        last = int(input("Enter ending port (1-65535): "))
        scan_ports(first, last)
    except ValueError as error:
        print(f"Input error: {error}")
