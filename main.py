import threading

from honeypot.server import run_ssh_server
# from honeypot.modbus_server import run_server as run_modbus

# Optional later
# from honeypot.http_server import run_http

def start_ssh():
    run_ssh_server()

# def start_modbus():
#     run_modbus()

if __name__ == "__main__":
    print("[+] Starting Adaptive SCADA Honeypot System...")

    t1 = threading.Thread(target=start_ssh)
    # t2 = threading.Thread(target=start_modbus)

    t1.start()
    # t2.start()

    t1.join()
    # t2.join()
