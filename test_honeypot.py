import socket
import time

def test_ssh_honeypot():
    print("Testing SSH Honeypot (Port 2222)...")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(25)
        s.connect(("127.0.0.1", 2222))
        
        # Read the banner/username prompt
        data = s.recv(1024).decode()
        print(f"Received: {data.strip()}")
        assert "Username:" in data
        
        # Send username
        s.send(b"admin\n")
        
        # Read password prompt
        data = s.recv(1024).decode()
        print(f"Received: {data.strip()}")
        assert "Password:" in data
        
        # Send password
        s.send(b"admin\n")
        
        # See what happens next (might enter shell or deny depending on adaptive strategy)
        time.sleep(1)
        data = s.recv(1024).decode()
        print(f"Received: {data.strip()}")
        
        s.close()
        print("SSH Honeypot Test: PASS")
        return True
    except Exception as e:
        print(f"SSH Honeypot Test: FAIL ({e})")
        return False

def test_modbus_honeypot():
    print("Testing Modbus Honeypot (Port 5020)...")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        s.connect(("127.0.0.1", 5020))
        s.close()
        print("Modbus Honeypot Test: PASS (Port is open)")
        return True
    except Exception as e:
        print(f"Modbus Honeypot Test: FAIL ({e})")
        return False

if __name__ == "__main__":
    ssh_ok = test_ssh_honeypot()
    
    if ssh_ok:
        print("\nAll tests passed successfully!")
    else:
        print("\nSome tests failed!")
