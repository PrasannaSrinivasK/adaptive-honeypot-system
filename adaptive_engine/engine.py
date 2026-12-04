import time
import random

def get_adaptive_response(attack_type):
    """
    Returns a dictionary containing the strategy to apply.
    """
    strategies = {
        "Brute Force Bot": {
            "action": "delay",
            "value": random.uniform(10, 20), # Increased tarpit
            "message": "Authentication failed. Server is under heavy load."
        },
        "Privilege Escalation Attempt": {
            "action": "fake_success",
            "message": "Last login: Wed Apr 8 14:22:10 2026 from 192.168.1.15\n[root@scada-server ~]# "
        },
        "Manual Intrusion": {
            "action": "fake_info",
            "message": "Warning: System load is high. Terminal session restricted.\n",
            "delay": 2
        },
        "Suspicious Repeated Attempt": {
            "action": "lock",
            "message": "Too many failed attempts from your IP. Access locked for 1 hour."
        },
        "Unknown": {
            "action": "reject",
            "message": "Access denied."
        }
    }

    return strategies.get(attack_type, strategies["Unknown"])

def apply_adaptive_behavior(client, strategy):
    """
    Executes the adaptive behavior on the client socket.
    """
    action = strategy.get("action")

    if action == "delay":
        time.sleep(strategy["value"])
        client.send(strategy["message"].encode() + b"\n")

    elif action == "fake_success":
        client.send(b"Access Granted.\n")
        time.sleep(1)
        client.send(strategy["message"].encode())
        # In a real scenario, we'd start a fake shell here.
        # For Phase 2, we just simulate the entry.
        return True # Signal to enter "fake shell" mode

    elif action == "fake_info":
        time.sleep(strategy.get("delay", 0))
        client.send(strategy["message"].encode())

    elif action == "lock":
        client.send(strategy["message"].encode() + b"\n")
        time.sleep(2)
        return "LOCK" # Signal to terminate connection immediately

    else:
        client.send(strategy["message"].encode() + b"\n")

    return False
