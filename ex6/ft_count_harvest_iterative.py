def ft_count_harvest_iterative() -> None:
    until = int(input("Days until harvest: "))

    for i in range(1, until + 1):
        print("Day", i)

    print("Harvest time!")
