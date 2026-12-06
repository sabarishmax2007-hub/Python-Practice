message = input().lower()

keypad = {}
keys = {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz"
}

for key, letters in keys.items():
    for i in range(len(letters)):
        keypad[letters[i]] = str(key) * (i + 1)

keypad[" "] = "0"

result = []
total_time = 0
previous_key = ""

for char in message:
    presses = keypad[char]

    current_key = presses[0]

    if current_key == previous_key and current_key != "0":
        total_time += 2

    total_time += len(presses)
    result.append(presses)

    previous_key = current_key

print(" ".join(result))
print(total_time)