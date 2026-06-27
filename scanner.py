import socket

def scan_port(ip, port):
  try:
    sock = socket.socket()
    sock.settimeout(10)

    result = sock.connect_ex((ip, port))
  finally:
    sock.close()

  return result ==0

def open_ports(ip, port):
  pass
