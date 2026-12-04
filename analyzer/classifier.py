def classify_attack(features):
    """
    Improved classification logic for adaptive responses.
    """
    # 1. BRUTE FORCE BOT
    # If using common passwords and doing it quickly.
    if features["is_common_pass"] == 1 and features["avg_request_time"] < 1.0:
        return "Brute Force Bot"

    # 2. PRIVILEGE ESCALATION ATTEMPT
    # If targeting critical users like 'root' or 'admin'.
    elif features["is_admin_attempt"] == 1:
        return "Privilege Escalation Attempt"

    # 3. MANUAL INTRUSION
    # If the session duration is long and requests are spaced out (human-like).
    elif features["session_time"] > 10 and features["avg_request_time"] > 3.0:
        return "Manual Intrusion"

    # 4. SUSPICIOUS REPEATED ATTEMPT
    # If it's a short session but not clearly a bot yet.
    elif features["request_count"] >= 3:
        return "Suspicious Repeated Attempt"

    else:
        return "Unknown"
