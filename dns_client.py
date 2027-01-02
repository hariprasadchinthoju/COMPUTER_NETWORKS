import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    name = input("Domain (or exit): ")
    if name.strip().lower() == "exit":
        break
    s.sendto(name.encode(), ("127.0.0.1", 5028))
    data, _ = s.recvfrom(1024)
    print("IP:", data.decode())

s.close()