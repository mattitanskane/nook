import socket
from threading import Thread
from django.apps import AppConfig
from django.conf import settings

class NookChatConfig(AppConfig):
    name = 'nook_chat'


# client_sockets = set()
# s = socket.socket()
# s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# s.bind((settings.SERVER_HOST, settings.SERVER_PORT))
# s.listen(5)
# print(f"[*] Listening as {settings.SERVER_HOST}:{settings.SERVER_PORT}")

# def listen_for_client(client_socket):
#     while True:
#         try:
#             # Listen for messages from client_socket
#             msg = client_socket.recv(1024).decode()
#             print(f"{msg}")
#         except Exception as e:
#             # Remove client_socket on expection
#             print(f"[!] Error: {e}")
#             client_sockets.remove(client_socket)

#         for client_socket in client_sockets:
#             client_socket.send(msg.encode())


# # Listen for new connections
# while True:
#     client_socket, client_address = s.accept()
#     print(f"[+] {client_address} connected.")
#     client_sockets.add(client_socket)
#     t = Thread(target=listen_for_client, args=(client_socket,))
#     t.daemon = True
#     t.start()

# # close client sockets
# for client_socket in client_sockets:
#     client_socket.close()
# # close server socket
# s.close()