import socket

records = {
    "library.school.local": "192.168.28.10",
    "portal.school.local": "192.168.28.11",
    "lab.school.local": "192.168.28.12",
    "mail.school.local": "192.168.28.13",
    "www.school.local": "192.168.28.14"
}

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 5028))
print("DNS server running on 127.0.0.1:5028...")

while True:
    data, addr = s.recvfrom(1024)
    name = data.decode().strip().lower()
    ip = records.get(name, "Domain not found")
    print("Domain received:", name)
    print("IP address:", ip)
    s.sendto(ip.encode(), addr)