def ft_count_harvest_recursive() -> None:
    until = int(input("Days until harvest: "))

    def count_helper(n: int) -> None:
        if n <= 0:
            return
        if n > 1:
            count_helper(n - 1)
        print("Day", n)

    count_helper(until)
    print("Harvest time!")
