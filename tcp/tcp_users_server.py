import socket

def server():
    messages = []
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_address = ('localhost', 12345)
    server_socket.bind(server_address)

    server_socket.listen(10)
    print("User server started, connecting...")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"User with address {client_address} has connected to the server")

        data = client_socket.recv(1024).decode()
        print(f"A user with the address: {client_address} sent a message: {data}")
        messages.append(data)

        response = "\n".join(messages)
        #client_socket.send(response.encode())
        client_socket.sendall(response.encode('utf-8'))

        client_socket.close()


if __name__ == "__main__":
    server()