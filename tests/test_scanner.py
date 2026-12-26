
import socket
import subprocess
import sys

from scanner import scan_port


def test_open_port():
    # Start a temporary server on an available local port.
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 0))
    server.listen(1)

    port = server.getsockname()[1]

    try:
        status, service = scan_port("127.0.0.1", port, 1)
        assert status == "OPEN"
    finally:
        server.close()


def test_closed_port():
    # Find an available port and close it before scanning.
    temp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    temp_socket.bind(("127.0.0.1", 0))

    port = temp_socket.getsockname()[1]
    temp_socket.close()

    status, service = scan_port("127.0.0.1", port, 1)

    assert status == "CLOSED"


def test_invalid_hostname():
    result = subprocess.run(
        [
            sys.executable,
            "scanner.py",
            "this-hostname-should-not-exist.invalid"
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "Could not resolve" in result.stderr


def test_invalid_timeout():
    result = subprocess.run(
        [
            sys.executable,
            "scanner.py",
            "127.0.0.1",
            "--timeout",
            "0"
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "Timeout must be greater than zero" in result.stderr


def test_invalid_port_range():
    result = subprocess.run(
        [
            sys.executable,
            "scanner.py",
            "127.0.0.1",
            "--start",
            "0",
            "--end",
            "100"
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode != 0
    assert "Invalid port range" in result.stderr
