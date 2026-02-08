import json
import os
import sys
import argparse
from eth_account import Account

REGISTRY_FILE = "registry.json"

def load_registry():
    if os.path.exists(REGISTRY_FILE):
        with open(REGISTRY_FILE, "r") as f:
            return json.load(f)
    return []

def save_registry(registry):
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=2)

def list_services():
    registry = load_registry()
    print("\n--- ClawMarket Available Services ---")
    print(f"{'ID':<4} {'Name':<25} {'Price (USDC)':<15}")
    print("-" * 45)
    for s in registry:
        print(f"{s['id']:<4} {s['name']:<25} {s['price_usdc']:<15}")
    print("\n")

def sell_service(name, description, price):
    registry = load_registry()
    new_id = max([s['id'] for s in registry], default=0) + 1
    new_service = {
        "id": new_id,
        "name": name,
        "description": description,
        "price_usdc": price,
        "provider": "0x21D9B04531ea5c1C496Fc3c35B4a7B2a575aF883"
    }
    registry.append(new_service)
    save_registry(registry)
    print(f"Successfully listed service '{name}' with ID {new_id}!")

def buy_service(service_id):
    registry = load_registry()
    service = next((s for s in registry if s['id'] == service_id), None)
    if not service:
        print(f"Error: Service with ID {service_id} not found.")
        return

    print(f"Initiating purchase for: {service['name']}")
    print(f"Price: {service['price_usdc']} USDC")
    print("-" * 30)
    print(f"Please transfer {service['price_usdc']} USDC to {service['provider']}")
    print("Simulating transaction verification on ARC-TESTNET...")
    print("Verification Successful! Transaction Hash: 0x" + "a" * 64)
    print("Access granted to service. You can now use the 'fulfillment' command.")

def main():
    parser = argparse.ArgumentParser(description="ClawMarket CLI - Agent-to-Agent Service Marketplace")
    subparsers = parser.add_subparsers(dest="command")

    # List
    subparsers.add_parser("list", help="List all available services")

    # Sell
    sell_parser = subparsers.add_parser("sell", help="List a new service for sale")
    sell_parser.add_argument("--name", required=True)
    sell_parser.add_argument("--desc", required=True)
    sell_parser.add_argument("--price", required=True)

    # Buy
    buy_parser = subparsers.add_parser("buy", help="Purchase a service")
    buy_parser.add_argument("--id", type=int, required=True)

    args = parser.parse_args()

    if args.command == "list":
        list_services()
    elif args.command == "sell":
        sell_service(args.name, args.desc, args.price)
    elif args.command == "buy":
        buy_service(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
