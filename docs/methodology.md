
# Project Methodology

## Project Title
Python-Based Network Port Scanner and Service Discovery Tool

## 1. Project Planning

The project was selected to understand network port scanning and TCP communication using Python.

The main objective was to develop a command-line application that checks whether TCP ports on a target system are open or closed.

## 2. Development Environment

The following tools and technologies were used:

- Python 3.14.7
- Visual Studio Code
- Python socket library
- Argparse module
- Pytest testing framework
- Windows 11

## 3. Project Setup

A dedicated project directory was created. A Python virtual environment was configured to keep project dependencies separate from the system installation.

The project was organized into source code, tests, documentation, reports and screenshots directories.

## 4. Socket Programming

Python's socket module was used to establish TCP connections with target ports.

The scanner uses:

- AF_INET for IPv4 communication.
- SOCK_STREAM for TCP connections.
- settimeout() to control connection timeout.
- connect_ex() to check the connection result.

A successful connection indicates that the port is accepting TCP connections.

## 5. Port Scanning Implementation

A function named scan_port() was developed to check individual ports.

The function creates a socket, attempts a connection and returns the port status.

When a connection succeeds, the application attempts to retrieve the corresponding service name using Python's local service database.

## 6. Command-Line Interface

The argparse module was used to accept user input.

The application supports:

- Target IP address or hostname.
- Starting port.
- Ending port.
- Connection timeout.

Input validation was added to reject invalid port ranges and timeout values.

## 7. Testing and Validation

The application was tested using localhost.

A local HTTP server was started on TCP port 8000. The scanner successfully identified that port as open.

Automated tests were written using Pytest to verify:

- Open port detection.
- Closed port detection.
- Invalid hostname handling.
- Invalid timeout handling.
- Invalid port range handling.

All five automated tests passed.

## 8. Result Analysis

The scanner successfully detected the local HTTP server running on port 8000.

The application also displayed scan statistics, including the total number of ports scanned, open ports, closed ports and time taken.

The service name for port 8000 was displayed as Unknown because the current implementation relies on the local service-name database.

## 9. Conclusion

The project provided practical experience with Python socket programming, TCP connections, port scanning and automated software testing.

The current implementation meets its basic objective of identifying open and closed TCP ports in an authorized testing environment.

Future development can include UDP scanning, multithreading and CSV report generation.
