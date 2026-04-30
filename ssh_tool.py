import netmiko
import sys
from typing import Optional

def is_config_command(vendor: str, command: str) -> bool:
    """
    Detects if a command will modify the device configuration.
    """
    config_keywords = {
        "cisco_ios": ["conf t", "interface", "ip address", "router", "no ", "shutdown", "description", "ip route", "username", "line vty"],
        "huawei": ["system-view", "interface", "ip address", "ospf", "undo ", "shutdown", "description", "ip route-static", "user-interface"],
        "mikrotik_routeros": ["/ip", "/routing", "/interface", "/system", "add", "set", "remove", "enable", "disable", "edit"]
    }
    
    cmd_lower = command.lower().strip()
    
    # MikroTik specific detection
    if vendor == "mikrotik_routeros":
        if any(x in cmd_lower for x in ["add", "set", "remove", "enable", "disable", "edit"]):
            return True
        return False

    keywords = config_keywords.get(vendor, [])
    for kw in keywords:
        if kw in cmd_lower:
            return True
    return False

def execute_ssh_command(host: str, username: str, password: str, vendor: str, command: str) -> str:
    """
    Connects to a device and executes a command. 
    Pauses for manual confirmation if it's a configuration change.
    """
    device_params = {
        'device_type': vendor,
        'host': host,
        'username': username,
        'password': password,
        'secret': password,
    }

    if is_config_command(vendor, command):
        print(f"\n[DANGER] AI is requesting a configuration change on {host}:")
        print(f"COMMAND: {command}")
        confirm = input("Allow this change? (y/n): ").strip().lower()
        if confirm != 'y':
            return "USER_ABORTED: The user denied the configuration change."

    try:
        connection = netmiko.ConnectHandler(**device_params)
        
        # Netmiko handles entering/exiting config mode automatically for send_config_set
        if is_config_command(vendor, command):
            output = connection.send_config_set([command])
        else:
            output = connection.send_command(command)
            
        connection.disconnect()
        return output
    except Exception as e:
        return f"SSH_ERROR: {str(e)}"
