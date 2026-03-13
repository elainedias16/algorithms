qtd_tests = int(input())

for _ in range(qtd_tests):
    len_bridge, qtd_zombies = map(int, input().split())
    positions = list(map(int, input().split()))

    min_time = 0
    max_time = 0

    for p in positions:
        near = min(p, len_bridge - p)
        far = max(p, len_bridge - p)

        min_time = max(min_time, near)
        max_time = max(max_time, far)

    print(min_time, max_time)

