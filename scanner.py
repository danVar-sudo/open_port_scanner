import socket

target = input("Enter IP or domain: ")
port_start = int(input("Start port: "))
port_end = int(input("End port: "))


def port_scanner(target, port_start, port_end):
  try:
    ip = socket.gethostbyname(target)

    print(f"Scanning started {ip}")

    for port in range(port_start, port_end + 1):
      sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
      sock.settimeout(1)
      result = sock.connect_ex((ip, port))
      if result == 0:
        print("Port {} is open".format(port))
      sock.close()
  except gaierror as e:
    print(f'Something went wrong: {e}')

port_scanner(target, port_start, port_end)
