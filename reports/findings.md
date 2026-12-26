
# Network Port Scanner - Test Findings

## 1. Testing Environment

| Item | Details |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.14.7 |
| Testing Framework | Pytest 9.2.0 |
| Development Environment | Visual Studio Code |
| Target | Localhost (127.0.0.1) |
| Scan Type | TCP Connect Scan |

## 2. Test Results

### Test 1: Open Port Detection

A local HTTP server was started on TCP port 8000 using Python's built-in HTTP server.

Command:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

The scanner was then executed against port 8000.

```powershell
python scanner.py 127.0.0.1 --start 8000 --end 8000
```

Observed result:

- Port 8000 was detected as OPEN.
- The scanner reported one open port.
- The service name was displayed as Unknown.

### Test 2: Closed Port Detection

The automated test created an available local port, closed its temporary socket and checked that the scanner reported the port as CLOSED.

Result: PASSED.

### Test 3: Invalid Hostname

An invalid hostname was supplied to the scanner.

Result: The application displayed an error instead of continuing with the scan.

### Test 4: Invalid Timeout

A timeout value of zero was supplied.

Result: The application rejected the input.

### Test 5: Invalid Port Range

A port range beginning at port zero was supplied.

Result: The application rejected the invalid range.

## 3. Automated Test Summary

| Test Case | Result |
|---|---|
| Open port detection | PASSED |
| Closed port detection | PASSED |
| Invalid hostname | PASSED |
| Invalid timeout | PASSED |
| Invalid port range | PASSED |

Total tests: 5

Passed: 5

Failed: 0

## 4. Observations

The scanner successfully identified an open TCP port on the local machine. It also handled invalid inputs as expected during testing.

The service name for port 8000 appeared as Unknown. This is because the current implementation uses Python's local service-name database rather than actively identifying the application running on a port.

## 5. Limitations

- Only TCP connections are tested.
- The scanner does not identify filtered ports separately.
- Service identification is limited to the local service-name database.
- Testing was performed on localhost.

## 6. Conclusion

The testing process confirmed that the main scanning functions worked as expected in the local environment. All five automated tests passed.

Further testing on additional authorized systems and networks would be required to evaluate the scanner under different network conditions.
