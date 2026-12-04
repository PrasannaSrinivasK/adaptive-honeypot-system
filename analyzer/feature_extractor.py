import time

def extract_features(username, password, session_time, request_count):
    """
    Enhanced feature extraction for better attack classification.
    """
    features = {}

    # Identify if trying to escalate privileges
    critical_users = ["root", "admin", "administrator", "support", "service"]
    features["is_admin_attempt"] = 1 if username.lower() in critical_users else 0

    # Password complexity and length
    features["password_length"] = len(password)
    features["is_short_pass"] = 1 if len(password) < 6 else 0
    
    # Session dynamics
    features["session_time"] = session_time
    features["request_count"] = request_count
    
    # Speed of entry (rough estimate)
    # If requests are happening very quickly, it's likely a bot.
    if request_count > 0:
        features["avg_request_time"] = session_time / request_count
    else:
        features["avg_request_time"] = session_time

    # Specific pattern: trying common default passwords
    common_passwords = ["123456", "password", "admin", "1234", "qwerty"]
    features["is_common_pass"] = 1 if password.lower() in common_passwords else 0

    return features
