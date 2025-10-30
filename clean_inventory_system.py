import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data = {}


def add_item(item: str, qty: int = 0, logs=None):
    """Add an item and quantity to the inventory."""
    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid types for item or quantity.")
        return

    if qty < 0:
        logging.warning("Negative quantity not allowed: %s (%d)", item, qty)
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %d of %s", qty, item)


def remove_item(item: str, qty: int):
    """Remove a specified quantity of an item."""
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid types for item or quantity in remove_item.")
        return

    if item not in stock_data:
        logging.warning("Attempted to remove non-existent item: %s", item)
        return

    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
            logging.info("Removed item completely: %s", item)
        else:
            logging.info("Removed %d of %s", qty, item)
    except KeyError as err:
        logging.error("KeyError while removing item: %s", err)


def get_qty(item: str) -> int:
    """Return the quantity of a given item."""
    if not isinstance(item, str):
        logging.error("Invalid type for item in get_qty.")
        return 0
    return stock_data.get(item, 0)


def load_data(file_name: str = "inventory.json"):
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            stock_data = json.load(file)
        logging.info("Data loaded successfully from %s", file_name)
    except (FileNotFoundError, json.JSONDecodeError) as err:
        logging.error("Error loading data: %s", err)


def save_data(file_name: str = "inventory.json"):
    """Save current inventory data to a JSON file."""
    try:
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(stock_data, file, indent=4)
        logging.info("Data saved successfully to %s", file_name)
    except OSError as err:
        logging.error("Error saving data: %s", err)


def print_data():
    """Print the inventory data in a readable format."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold: int = 5):
    """Return list of items below the given threshold."""
    if not isinstance(threshold, int):
        logging.warning("Threshold must be an integer.")
        return []
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main function to test the inventory system."""
    add_item("apple", 10)
    add_item("banana", 2)
    remove_item("apple", 3)
    remove_item("orange", 1)
    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items: {check_low_items()}")
    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
