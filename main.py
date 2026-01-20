import socket

UDP_IP = "127.0.0.1"
UDP_PORT = 5005


MESSAGE = b"Hello, World!"

socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
socket.sendto(MESSAGE, (UDP_IP, UDP_PORT))
