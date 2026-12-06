s = input().strip()

required = len(set(s))
freq = {}

left = 0
formed = 0

best_length = len(s) + 1
best_start = 0

for right in range(len(s)):
    ch = s[right]
    freq[ch] = freq.get(ch, 0) + 1

    if freq[ch] == 1:
        formed += 1

    while formed == required:
        current_length = right - left + 1

        if current_length < best_length:
            best_length = current_length
            best_start = left

        left_char = s[left]
        freq[left_char] -= 1

        if freq[left_char] == 0:
            formed -= 1

        left += 1

print(best_length, best_start + 1)
print(s[best_start:best_start + best_length])