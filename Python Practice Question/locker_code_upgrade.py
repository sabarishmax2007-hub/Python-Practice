t = int(input())

for _ in range(t):
    old_code = input().strip()
    code = list(old_code)

    i = len(code) - 2

    while i >= 0 and code[i] >= code[i + 1]:
        i -= 1

    if i == -1:
        print("NO UPGRADE")
        continue

    j = len(code) - 1

    while code[j] <= code[i]:
        j -= 1

    code[i], code[j] = code[j], code[i]
    code[i + 1:] = reversed(code[i + 1:])

    new_code = ''.join(code)
    difference = int(new_code) - int(old_code)

    print(new_code, difference)