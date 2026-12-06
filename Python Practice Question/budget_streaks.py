n, b = map(int, input().split())
arr = list(map(int, input().split()))

prefix = 0
freq = {0: 1}
lengths = {0: [0]}

count = 0
longest = 0

for i in range(1, n + 1):
    prefix += arr[i - 1]

    target = prefix - b

    if target in freq:
        count += freq[target]
        longest = max(longest, i - min(lengths[target]))

    freq[prefix] = freq.get(prefix, 0) + 1
    lengths.setdefault(prefix, []).append(i)

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)