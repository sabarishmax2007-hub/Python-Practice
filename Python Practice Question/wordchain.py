p = int(input())
n = int(input())

words = input().split()

used = set()
previous = ""
longest = ""
lost = False

for i, word in enumerate(words):

    word = word.lower()

    player = (i % p) + 1
    turn = i + 1

    if len(word) < 3:
        print(f"Player {player} loses at turn {turn}: TOO SHORT")
        lost = True
        break

    if previous != "" and word[0] != previous[-1]:
        print(f"Player {player} loses at turn {turn}: WRONG START")
        lost = True
        break

    if word in used:
        print(f"Player {player} loses at turn {turn}: REPEATED")
        lost = True
        break

    used.add(word)

    if len(word) > len(longest):
        longest = word

    previous = word

if not lost:
    print(f"No one lost. Longest word: {longest}")