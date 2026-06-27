from scanner import scan_port
import pyfiglet

banner = pyfiglet.figlet_format("TCP PORT SCANNER")

target = input("Enter IP or domain: ")
start = int(input("Start port: "))
end = int(input("End port: "))

print(banner)
print(scan_port(f"{target}", start))
