#!/usr/bin/env python3
"""
automation.py

A simple network utility script to verify device connectivity using ping.
"""

import os
import platform


def ping_host(host: str, count: int = 3) -> bool:
    """
    Ping a host and return True if reachable, False otherwise.

    Args:
        host (str): The target hostname or IP address.
        count (int): Number of ping attempts (default: 3).

    Returns:
        bool: True if the host responds, False otherwise.
    """
    # Use -n for Windows, -c for Unix-like systems
    param = "-n" if platform.system().lower() == "windows" else "-c"
    
    # Suppress ping output; rely on exit code for success/failure
    result = os.system(f"ping {param} {count} {host} > /dev/null 2>&1")
    return result == 0


def main():
    # List of devices to check (extend as needed)
    devices = ["127.0.0.1"]  # Example: localhost

    print("Checking device connectivity...\n")
    for device in devices:
        status = "up" if ping_host(device) else "down"
        print(f"{device} is {status}")


if __name__ == "__main__":
    main()