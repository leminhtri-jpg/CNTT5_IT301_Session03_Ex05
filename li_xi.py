"""Đếm số cách đi trên bản đồ trò chơi "Lì xì" của ví MoMo."""


def route_count(cells):
    if cells < 0:
        return 0

    if cells <= 1:
        return 1

    # Ban đầu, previous là số cách đi 0 ô và current là số cách đi 1 ô.
    previous, current = 1, 1

    for _ in range(2, cells + 1):
        previous, current = current, previous + current

    return current


if __name__ == "__main__":
    for cells in (1, 2, 5, 10):
        print(f"Bản đồ {cells} ô:", route_count(cells), "cách đi")
    print("Bản đồ 0 ô (đã ở đích):", route_count(0), "cách đi")
    print("Bản đồ 40 ô:", route_count(40), "cách đi")
    print("Bản đồ 80 ô:", route_count(80), "cách đi")