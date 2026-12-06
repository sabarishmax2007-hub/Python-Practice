t = int(input())

for _ in range(t):
    original = int(input())
    num = original

    while True:
        num = (num + 1) % 1000000
        s = str(num).zfill(6)

        left = 0
        right = 5
        is_palindrome = True

        while left < right:
            if s[left] != s[right]:
                is_palindrome = False
                break

            left += 1
            right -= 1

        if is_palindrome:
            break

    distance = (num - original) % 1000000
    print(s, distance)