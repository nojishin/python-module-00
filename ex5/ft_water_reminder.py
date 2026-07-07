def ft_water_reminder() -> None:
    since = int(input("Days since last watering: "))

    if since >= 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
