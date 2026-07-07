def ft_seed_inventory(seed_type: str, quantiuty: int, unit: str) -> None:
    info_str: str

    match unit:
        case "packets":
            info_str = f"{quantiuty} {unit} available"
        case "grams":
            info_str = f"{quantiuty} {unit} total"
        case "area":
            info_str = f"covers {quantiuty} square meters"
        case _:
            print("Unknown unit type")
            return

    print(f"{seed_type.capitalize()} seeds: {info_str}")
