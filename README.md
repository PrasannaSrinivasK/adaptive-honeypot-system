# Adaptive Honeypot System

A modular Python honeypot prototype for observing connection attempts, collecting interaction data, extracting basic behavioral features, classifying activity with rule-based logic, and selecting simulated adaptive responses.

## Current implementation

- **SSH-like TCP honeypot:** Listens on TCP port `2222`, prompts for a username and password, and simulates limited shell responses for selected classifications. This is a custom TCP service, not a standards-compliant SSH server.
- **Event logging:** Stores connection details and classification results in a local SQLite database at `data/logs.db`.
- **Feature extraction:** Derives basic features such as session duration, request count, username category, password length, and common-password indicator.
- **Rule-based classification:** Assigns labels such as `Brute Force Bot`, `Privilege Escalation Attempt`, `Manual Intrusion`, and `Suspicious Repeated Attempt`.
- **Adaptive response simulation:** Applies response strategies such as delay, simulated success, restricted information, or connection lock.
- **Optional Modbus service:** `honeypot/modbus_server.py` contains a separate Modbus TCP server implementation. It is not started by `main.py` in the current configuration.

## Development stages and roadmap

The project is being developed in three stages:

1. **Stage 1 – Core Honeypot and Logging:** Establishing the honeypot environment and collecting interaction logs.
2. **Stage 2 – Rule-Based Detection and Adaptation (current implementation):** Using predefined rules to classify suspicious activity, analyze captured behavior, and select simulated adaptive responses.
3. **Stage 3 – AI/ML-Based Automation (planned):** Planned integration of supervised machine-learning techniques, including Random Forest classification, to support automated attack analysis. This stage is not implemented in the current version.

## Project structure

```text
adaptive-honeypot/
├── adaptive_engine/
│   └── engine.py
├── analyzer/
│   ├── classifier.py
│   └── feature_extractor.py
├── data/
│   └── .gitkeep
├── honeypot/
│   ├── logger.py
│   ├── modbus_server.py
│   └── server.py
├── test_honeypot.py
├── main.py
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.10+
- `pymodbus==2.5.3` is needed only if you intend to run the optional Modbus server. The main SSH-like honeypot uses Python standard-library modules.

Install the optional dependency with:

```bash
python -m pip install -r requirements.txt
```

## Run the SSH-like honeypot

From the project directory:

```bash
python main.py
```

The service listens on `0.0.0.0:2222`. Connect to it from a separate terminal or an isolated lab machine:

```bash
nc 127.0.0.1 2222
```

## Run the optional Modbus service

The Modbus server is separate and is not launched by `main.py`:

```bash
python -m honeypot.modbus_server
```

## Run the test

Start the SSH-like honeypot in one terminal, then run this in another:

```bash
python test_honeypot.py
```

Note: the test script also defines a Modbus connectivity test, but the current `__main__` section only invokes the SSH-like honeypot test.

## Important security and privacy warning

**Use this project only in an isolated, authorized lab environment. Do not expose it directly to the public internet or run it on a production network.**

The current logger stores submitted usernames and passwords in plaintext in `data/logs.db`. Do not use real credentials, and do not publish the generated database or real captured interaction logs. The database is intentionally excluded from this repository.

## Scope and limitations

This repository contains a prototype with rule-based classification and simulated adaptive responses. It does not currently include a trained machine-learning model, a dashboard, or a production-grade SSH implementation. The Modbus server is present as a separate optional component and is not integrated into the default startup flow.
