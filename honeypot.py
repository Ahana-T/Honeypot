import socket
from datetime import datetime

HOST = "0.0.0.0"     # Listen on all interfaces
PORT = 2222         # Fake SSH port (not real SSH)

log_file = "honeypot_logs.txt"

def log_attack(addr, data):
    with open(log_file, "a") as f:
        f.write(f"[{datetime.now()}] Connection from {addr[0]}:{addr[1]}\n")
        f.write(f"Data: {data}\n")
        f.write("-" * 50 + "\n")

def start_honeypot():
    print("Starting Honeypot...")
    print(f"Listening on port {PORT}...")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    while True:
        client, addr = server.accept()
        print(f"Connection received from {addr[0]}:{addr[1]}")

        try:
            data = client.recv(1024).decode(errors="ignore")
            log_attack(addr, data)

            # Fake response to attacker
            fake_banner = "SSH-2.0-OpenSSH_7.4\r\n"
            client.send(fake_banner.encode())

        except Exception as e:
            print("Error:", e)

        finally:
            client.close()

if __name__ == "__main__":
    start_honeypot()
