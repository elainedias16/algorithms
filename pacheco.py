import sys
input = sys.stdin.readline

def can_divide(dist, K, max_day):
    days = 1
    current = 0

    for d in dist:
        if current + d > max_day:
            days += 1
            current = d
        else:
            current += d

    return days <= K + 1


def solve(dist, K):
    left = max(dist)
    right = sum(dist)
    answer = right

    while left <= right:
        mid = (left + right) // 2

        if can_divide(dist, K, mid):
            answer = mid
            right = mid - 1
        else:
            left = mid + 1

    return answer



testes = int(input())

for _ in range(testes):
    N, K = map(int, input().split())

    dist = [int(input()) for _ in range(N + 1)]

    print(solve(dist, K))