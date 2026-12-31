
import csv
import os
from datetime import date, timedelta

FILE = "inventory.csv"
FIELDS = ["device", "owner", "warranty_end"]


# Load inventory records
def load():
    if not os.path.exists(FILE):
        return []

    with open(FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Display inventory records
def display(records, heading):
    print(f"\n========== {heading} ==========")

    if not records:
        print("No matching inventory records found.")
        return

    for r in records:
        print(f"\nDevice: {r['device'].upper()}")
        print(f"Owner: {r['owner']}")
        print(f"Warranty End: {r['warranty_end']}")
        print("---------------------------------------")


# Save inventory records
def save(records):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


# Main program
while True:

    choice = input(
        "\n1 Add  2 List  3 Expired warranties "
        "4 Search  5 Expiring soon  6 Exit: "
    ).strip()

    # Add device
    if choice == "1":
        device = input("Device: ").strip()
        owner = input("Owner: ").strip()

        if not device or not owner:
            print("Device name and owner cannot be empty.")
            continue

        records = load()

        if any(r["device"].lower() == device.lower() for r in records):
            print("This device already exists.")
            continue

        warranty = input("Warranty end (YYYY-MM-DD): ").strip()

        try:
            warranty = date.fromisoformat(warranty).isoformat()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            continue

        records.append({
            "device": device,
            "owner": owner,
            "warranty_end": warranty
        })

        save(records)
        print("Device added successfully.")

    # List all devices
    elif choice == "2":
        display(load(), "INVENTORY RECORDS")

    # Expired warranties
    elif choice == "3":
        today = date.today().isoformat()

        expired = [
            r for r in load()
            if r["warranty_end"] < today
        ]

        display(expired, "EXPIRED WARRANTIES")

    # Search devices
    elif choice == "4":
        term = input("Enter device name or owner: ").strip().lower()

        if not term:
            print("Please enter a search term.")
            continue

        results = [
            r for r in load()
            if term in r["device"].lower()
            or term in r["owner"].lower()
        ]

        display(results, "SEARCH RESULTS")

    # Warranties expiring within 30 days
    elif choice == "5":
        today = date.today()
        limit = today + timedelta(days=30)

        upcoming = [
            r for r in load()
            if today <= date.fromisoformat(r["warranty_end"]) <= limit
        ]

        display(upcoming, "WARRANTIES EXPIRING SOON")

    # Exit
    elif choice == "6":
        print("Exiting Inventory Management System.")
        break

    else:
        print("Invalid choice. Please select 1-6.")
