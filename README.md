
# Python-Based Network Port Scanner

A simple TCP port scanning tool developed using Python socket programming. It checks whether ports on a target system are open or closed and displays available service names.

## Project Overview

This project was developed to understand how TCP port scanning works at a basic level. It uses Python's built-in socket library to establish connections with target ports and identify which ones accept connections.

The scanner also supports hostname resolution, custom port ranges and timeout settings.

## Features

- TCP connect scanning
- Open and closed port detection
- Hostname-to-IP resolution
- Basic service name identification
- Custom starting and ending ports
- Configurable connection timeout
- Scan duration and result summary
- Input validation and error handling

## Technologies Used

- Python 3
- Socket programming
- Argparse
- Pytest
- Visual Studio Code

## Project Structure

```text
python-network-port-scanner/
│
├── scanner.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── tests/
│   └── test_scanner.py
│
├── screenshots/
│
├── reports/
│   └── findings.md
│
└── docs/
    └── methodology.md
```

## Requirements

- Python 3.10 or later
- Windows, Linux or macOS
- Pytest for running automated tests

## Installation

Clone the repository:

```bash
git clone https://github.com/Prakhyat2005/python-network-port-scanner.git
```

Move into the project directory:

```bash
cd python-network-port-scanner
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Scan the default port range (1–1024):

```bash
python scanner.py 127.0.0.1
```

Scan a specific range:

```bash
python scanner.py 127.0.0.1 --start 1 --end 100
```

Scan a single port:

```bash
python scanner.py 127.0.0.1 --start 8000 --end 8000
```

Change the connection timeout:

```bash
python scanner.py 127.0.0.1 --timeout 1
```

## Testing

Run automated tests using:

```bash
python -m pytest -v
```

Current test coverage includes:

- Open TCP port detection
- Closed TCP port detection
- Invalid hostname handling
- Invalid timeout handling
- Invalid port range handling

Latest recorded result: 5 tests passed.

## Limitations

- The current version supports TCP scanning only.
- It uses sequential scanning, so large port ranges may take time.
- Service identification relies on Python's local service-name database.
- It does not perform operating system detection or vulnerability assessment.
- A filtered port may appear closed because this version does not distinguish all network filtering conditions.

## Future Improvements

- UDP port scanning
- Multithreaded scanning
- Export results to CSV
- Improved service detection
- Graphical user interface

## Responsible Use

Use this tool only on systems you own or have explicit permission to test. Do not scan networks without authorization.

## Author

Prakhyat Goel

Cybersecurity Student
