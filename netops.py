import argparse
import sys
import os
import yaml
from ssh_tool import execute_ssh_command
from memory_tool import NetOpsMemory
from search_tool import web_search
from dotenv import load_dotenv

load_dotenv()

def load_inventory():
    inventory_path = os.path.join(os.path.dirname(__file__), "inventory.yaml")
    if os.path.exists(inventory_path):
        with open(inventory_path, 'r') as f:
            return yaml.safe_load(f).get('devices', [])
    return []

def get_device_by_name(name):
    devices = load_inventory()
    for d in devices:
        if d['name'] == name:
            return d
    return None

def main():
    parser = argparse.ArgumentParser(description="NetOps Toolset for Gemini CLI")
    subparsers = parser.add_subparsers(dest="tool", required=True, help="The tool to execute")

    # SSH TOOL
    ssh = subparsers.add_parser("ssh", help="Run a command on a network device")
    ssh.add_argument("--name", help="Device name from inventory.yaml")
    ssh.add_argument("--ip", help="Device IP (optional if --name is used)")
    ssh.add_argument("--user", default=os.getenv("DEVICE_USER"), help="Username")
    ssh.add_argument("--password", default=os.getenv("DEVICE_PASS"), help="Password")
    ssh.add_argument("--vendor", choices=["cisco_ios", "huawei", "mikrotik_routeros"], help="Vendor type")
    ssh.add_argument("--cmd", required=True, help="CLI command to execute")

    # SEARCH TOOL
    search = subparsers.add_parser("search", help="Search web for documentation")
    search.add_argument("--query", required=True, help="Search query")

    # MEMORY TOOLS
    save = subparsers.add_parser("save-memory", help="Save a fix")
    save.add_argument("--issue", required=True)
    save.add_argument("--cause", required=True)
    save.add_argument("--fix", required=True)

    get = subparsers.add_parser("get-memory", help="Retrieve past experiences")
    get.add_argument("--query", required=True)

    args = parser.parse_args()

    if args.tool == "ssh":
        ip, user, password, vendor = args.ip, args.user, args.password, args.vendor
        
        # If name is provided, look up details in inventory
        if args.name:
            device = get_device_by_name(args.name)
            if device:
                ip = ip or device.get('ip')
                user = user or device.get('user')
                password = password or device.get('password')
                vendor = vendor or device.get('vendor')
            else:
                print(f"[ERROR] Device '{args.name}' not found in inventory.yaml")
                sys.exit(1)

        if not all([ip, user, password, vendor]):
            print("[ERROR] Missing device details (IP, user, pass, or vendor).")
            sys.exit(1)

        result = execute_ssh_command(ip, user, password, vendor, args.cmd)
        print(result)
    
    elif args.tool == "search":
        print(web_search(args.query))
        
    elif args.tool == "save-memory":
        print(NetOpsMemory().save_experience(args.issue, args.cause, args.fix))
        
    elif args.tool == "get-memory":
        print(NetOpsMemory().search_memory(args.query))

if __name__ == "__main__":
    main()
