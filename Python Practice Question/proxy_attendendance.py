n = int(input())
roll_numbers = list(map(int, input().split()))

seen = set()
proxy = 0

for num in roll_numbers:

    if num < 1 or num > n:
        proxy += 1

    elif num in seen:
        proxy += 1

    else:
        seen.add(num)

absent = []

for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)