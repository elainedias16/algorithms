import sys

n = int(input())
weights = list(map(int, input().split()))

total_weights = sum(weights)
min_dif = float('inf')

possible_sum = {0}

for weight in weights:
    new_sum = set()
    for s in possible_sum:
        new_sum.add(s + weight)
    possible_sum.update(new_sum)


for s in possible_sum:
    bag_1 = s
    bag_2 = total_weights - s
    dif = abs(bag_1 - bag_2)
    
    if dif < min_dif:
        min_dif = dif

print(min_dif)