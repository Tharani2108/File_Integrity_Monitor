File Integrity Monitor

Intern Details

Name: S.Tharani 
Intern ID: CTIS9695
Duration: 4 Weeks
Project: File Integrity Monitor

Project Overview

The File Integrity Monitor is a Python-based security tool that monitors file integrity using SHA-256 hashing. The tool creates a baseline hash for a monitored file and compares it with newly generated hashes to detect unauthorized modifications.

Objectives

- Monitor critical files for integrity violations.
- Detect unauthorized modifications.
- Generate alerts when file contents change.
- Demonstrate the use of cryptographic hashing in cybersecurity.

Technologies Used

- Python 3.11
- hashlib
- json
- os
- Visual Studio Code

Project Workflow

1. Generate SHA-256 hash of the monitored file.
2. Store the hash in baseline.json.
3. Generate a new hash during subsequent executions.
4. Compare the current hash with the baseline hash.
5. Display an alert if the file has been modified.

Features

- SHA-256 Hash Generation
- Baseline Creation
- Integrity Verification
- Modification Detection
- JSON-Based Baseline Storage

Project Structure

FILE_INTEGRITY_MONITOR/

- documentation/
- MonitorFolder/
  - test.txt
- screenshots/
- baseline.json
- main.py
- README.md

How to Run

1. Open the project in VS Code.
2. Execute:
   python main.py
3. The program automatically creates a baseline if one does not exist.
4. Subsequent executions compare hashes and report modifications.

Future Enhancements

- Monitor multiple files.
- Real-time monitoring.
- Email alerts.
- GUI dashboard.
- Logging and reporting.

Conclusion

This project demonstrates how cryptographic hashing can be used to monitor file integrity and detect unauthorized modifications, providing a foundational security control commonly used in SOC and DFIR environments.