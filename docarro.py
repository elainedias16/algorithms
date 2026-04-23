qtd_houses : int
money_houses = []

qtd_houses = int(input())
money_houses = list(map(int, input().split()))



def solve(money_houses, i=0, memo=None):
    if memo is None:
        memo = {}
        
    if i >= len(money_houses):
        return 0
    
    if i in memo:
        return memo[i]
    
    rob = money_houses[i] + solve(money_houses, i + 2, memo)
    skip = solve(money_houses, i + 1, memo)
    
    memo[i] = max(rob, skip)
    return memo[i]


print(solve(money_houses))