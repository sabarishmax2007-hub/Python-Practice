capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))

total = 0
count = 0

for weight in weights:
    if total + weight <= capacity:
        total += weight
        count += 1
    else:
        break

if count == n:
    print("ALL IN", total)
else:
    waiting = n - count
    print(count, total, "WAITING", waiting)