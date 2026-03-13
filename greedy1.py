from typing import List

while True:
    n : int  # number of pots
    m : int  # number of people
    pots: List[int] = []
    
    heights : List[int] = []
    n, m = map(int, input().split())
    if n == 0 and m == 0:
        break

    for _ in range (n): # pots
        pots.append(int(input()))

    for _ in range (m): # people
        heights.append(int(input()))

    pots.sort()
    heights.sort()

    total_h = 0
    i = 0 # pointer for people
    j = 0  # pointer for pots

    while i < n and j < m :
        
        if pots[i] <= heights[j]:
            total_h += heights[j]
            i += 1
            j += 1
        else:
            j += 1


    if  i == n:
        print(total_h)
    else:
        print("no")