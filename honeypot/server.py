import socket
import time
import random

from analyzer.feature_extractor import extract_features
from analyzer.classifier import classify_attack
from honeypot.logger import log_event
from adaptive_engine.engine import get_adaptive_response, apply_adaptive_behavior


HOST = "0.0.0.0"
PORT = 2222


def run_fake_shell(client):
    """
    Simulates a very basic shell to keep the attacker engaged.
    """
    try:
        while True:
            command = client.recv(1024).decode().strip()

            if not command:
                break

            if command.lower() in ["exit", "logout"]:
                client.send(b"Connection to scada-server closed.\n")
                break

            elif command.lower() == "ls":
                client.send(b"config.yaml  logs/  modbus_service.py  plc_config.db\n")
            elif command.lower() == "whoami":
                client.send(b"root\n")
            elif command.lower() == "pwd":
                client.send(b"/root\n")
            elif command.lower() == "help":
                client.send(b"GNU bash, version 5.0.17(1)-release (x86_64-pc-linux-gnu)\nAvailable: ls, whoami, pwd, exit, help, cat\n")
            elif command.lower().startswith("cat"):
                client.send(b"Error: Access denied to system files.\n")
            else:
                client.send(f"sh: {command}: command not found\n".encode())

            client.send(b"[root@scada-server ~]# ")

    except Exception as e:
        print(f"[SHELL ERROR] {e}")


def run_ssh_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # Added for easier restarts
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"[+] SSH Honeypot running on port {PORT}")

    while True:
        client, addr = server.accept()
        start_time = time.time()

        print(f"[!] Connection from {addr}")

        try:
            attempts = 0
            max_attempts = 3
            request_count = 0
            is_compromised = False

            while attempts < max_attempts and not is_compromised:
                client.send(b"SSH Service Ready\nUsername: ")
                username_raw = client.recv(1024)
                if not username_raw: break
                username = username_raw.decode().strip()

                client.send(b"Password: ")
                password_raw = client.recv(1024)
                if not password_raw: break
                password = password_raw.decode().strip()

                attempts += 1
                request_count += 1

                end_time = time.time()
                session_time = end_time - start_time

                # Enhanced feature extraction
                features = extract_features(username, password, session_time, request_count)
                attack_type = classify_attack(features)

                # Log attempt
                log_event(
                    ip=addr[0],
                    username=username,
                    password=password,
                    command="",
                    session_time=session_time,
                    request_count=request_count,
                    attack_type=attack_type
                )

                # PHASE 2: ADAPTIVE BEHAVIOR
                strategy = get_adaptive_response(attack_type)
                print(f"[ADAPTIVE] Applying strategy: {strategy['action']} for attack: {attack_type}")

                is_compromised = apply_adaptive_behavior(client, strategy)

                if is_compromised == "LOCK":
                    break # Break the connection loop
                elif is_compromised:
                    run_fake_shell(client)
                elif attempts < max_attempts:
                    client.send(b"\nTry again.\n\n")
                else:
                    client.send(b"Too many failed attempts.\n")
                    client.send(b"Connection closed by remote host.\n")

            client.shutdown(socket.SHUT_RDWR)

        except Exception as e:
            print(f"[ERROR] {e}")

        client.close()


# 👇 This allows both standalone run AND main.py usage
if __name__ == "__main__":
    run_ssh_server()
