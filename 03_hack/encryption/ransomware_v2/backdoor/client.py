import socket

HOST = "192.168.188.130"
PORT = 4444

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))

        msg = sock.recv(1024)
        print(msg.decode("utf-8"))

if __name__ == "__main__":
    main()