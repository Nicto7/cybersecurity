import socket

HOST = "0.0.0.0"
PORT = 4444

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((HOST, PORT))
        sock.listen(1)
        print(f"In ascolto sulla porta {PORT}...")

        conn, addr = sock.accept()
        with conn:
            print(f"Connessione ricevuta da {addr}")
            msg = "this is the message from the server"
            conn.sendall(msg.encode("utf-8"))

if __name__ == "__main__":
    main()