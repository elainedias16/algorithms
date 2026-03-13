import sys

def count_pairs():
    line1 = sys.stdin.readline()
    if not line1:
        return
    
    parts = line1.split()
    if len(parts) < 2:
        return
        
    n = int(parts[0])
    s = int(parts[1])

  
    def get_numbers():
        count = 0
        while count < n:
            line = sys.stdin.readline()
            if not line:
                break
            for val in line.split():
                yield int(val)
                count += 1

    MAXV = 10001
    freq = [0] * MAXV

    for v in get_numbers():
        if v < MAXV:
            freq[v] += 1

    pairs = 0
    limit = min(s // 2, MAXV - 1)
    for i in range(1, limit + 1):
        j = s - i
        if j < 1 or j >= MAXV:
            continue

        if i < j:
            pairs += freq[i] * freq[j]
        elif i == j:
            # Combinação nCr: n * (n-1) / 2
            pairs += freq[i] * (freq[i] - 1) // 2

    print(pairs)

if __name__ == "__main__":
    count_pairs()