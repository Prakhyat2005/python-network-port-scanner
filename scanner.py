
import socket
import argparse
import time
from datetime import datetime


def scan_port(target, port, timeout):
    """Check whether a TCP port is open."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((target, port))

        if result == 0:
            try:
                service = socket.getservbyport(port, "tcp")
            except OSError:
                service = "Unknown"

            return "OPEN", service

        return "CLOSED", "Unknown"

    except socket.gaierror:
        return "ERROR", "Hostname could not be resolved"


def main():
    parser = argparse.ArgumentParser(
        description="Python Network Port Scanner"
    )

    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=1024)
    parser.add_argument("--timeout", type=float, default=0.5)

    args = parser.parse_args()

    if not (1 <= args.start <= args.end <= 65535):
        parser.error("Invalid port range. Use ports between 1 and 65535.")

    if args.timeout <= 0:
        parser.error("Timeout must be greater than zero.")

    try:
        target_ip = socket.gethostbyname(args.target)
    except socket.gaierror:
        parser.error("Could not resolve the target hostname.")

    print("\nPython Network Port Scanner")
    print("=" * 45)
    print("Target:", args.target)
    print("IP Address:", target_ip)
    print("Started:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 45)

    start_time = time.time()

    open_count = 0
    closed_count = 0

    for port in range(args.start, args.end + 1):
        status, service = scan_port(target_ip, port, args.timeout)

        if status == "OPEN":
            print(f"[+] Port {port} is OPEN - Service: {service}")
            open_count += 1
        else:
            closed_count += 1

    end_time = time.time()

    print("=" * 45)
    print("Scan completed.")
    print("Total ports scanned:", args.end - args.start + 1)
    print("Open ports found:", open_count)
    print("Closed ports:", closed_count)
    print(f"Time taken: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    main()
