#!/usr/bin/env python3
# Name: Amiish Sinha
# Date: 2025-09-11

import os
import subprocess

os.system("clear")

def get_gateway():
    try:
        result = subprocess.check_output("ip r | grep default", shell=True, text=True)
        return result.split()[2]
    except:
        return None

def ping_target(target):
    try:
        subprocess.run(["ping", "-c", "4", target], check=True)
    except:
        print("Ping failed.")

while True:
    print("\nNetwork Connectivity Test Menu")
    print("1. Display the default gateway")
    print("2. Test Local Connectivity (gateway)")
    print("3. Test Remote Connectivity (129.21.3.17)")
    print("4. Test DNS Resolution (www.google.com)")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        gw = get_gateway()
        if gw:
            print("Default Gateway is:", gw)
        else:
            print("Could not find default gateway.")

    elif choice == "2":
        gw = get_gateway()
        if gw:
            print("Pinging gateway:", gw)
            ping_target(gw)
        else:
            print("No gateway found.")

    elif choice == "3":
        print("Pinging remote IP 129.21.3.17...")
        ping_target("129.21.3.17")

    elif choice == "4":
        print("Pinging www.google.com...")
        ping_target("www.google.com")

    elif choice == "5":
        print("Exiting script. Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-5.")
