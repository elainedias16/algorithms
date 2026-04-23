qtd_floors = int(input())
cost = list(map(int, input().split()))

def solve(cost):
    n = len(cost)
    
    prev2 = 0  # custo até i-2
    prev1 = 0  # custo até i-1
    
    for i in range(2, n + 1):
        current = min(prev1 + cost[i-1],
                      prev2 + cost[i-2])
        prev2 = prev1
        prev1 = current
    
    return prev1

print(solve(cost))