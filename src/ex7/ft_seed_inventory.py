def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    info_str: str

    match unit:
        case "packets":
            info_str = f"{quantity} {unit} available"
        case "grams":
            info_str = f"{quantity} {unit} total"
        case "area":
            info_str = f"covers {quantity} square meters"
        case _:
            print("Unknown unit type")
            return

    print(f"{seed_type.capitalize()} seeds: {info_str}")
