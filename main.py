#!/usr/bin/env python3

from scanner import *
import pyfiglet

print(pyfiglet.figlet_format("PORT SCANNER"))

port_scanner(f"{target}", port_start, port_end)
