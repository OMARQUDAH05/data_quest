import sys


def get_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for i in sys.argv[1:]:
        try:
            if ":" not in i:
                raise Exception(f"Error - invalid parameter: '{i}'")
            k, q_str = i.split(":")
            q = int(q_str)
            if q < 0:
                raise Exception(
                  f"Error on item '{k}': " f"quantity cannot be negative: {q}"
                  )
            
            if inventory[k] > 0:
                raise Exception(f"Redundant item ’{k}’ - discarding")
            inventory[k] = q
        except ValueError as e:
            print(f"Quantity error for ’{k}’: {e}")
        except Exception as e:
            print(e)
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    print()

    inventory = get_inventory()
    print(f"Got inventory:  {inventory}")

    lst = [i for i in inventory.keys()]

    print(f"Item list: {lst}")
    print(f"Total quantity of the {len(inventory)}: {sum(inventory.values())}")

    for k, v in inventory.items():
        print(f"Item {k} represents"
              f" {round(v/sum(inventory.values())*100, 1)}%")
    maxk = max(inventory.values())
    mink = min(inventory.values())
    for k, v in inventory.items():
        if v == maxk:
            print(f"Item most abundant: {k} with quantity {v}")
        if v == mink:
            print(f"Item least abundant: {k} with quantity {v}")

    inventory["lucky_item"] = 42
    print(f"Updated inventory:  {inventory}")

if __name__ == "__main__":
    main()