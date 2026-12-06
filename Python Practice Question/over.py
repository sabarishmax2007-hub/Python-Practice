balls = input().split()

total = 0
wickets = 0
over_runs = 0
legal_balls = 0
deliveries = 0
over = 1

for ball in balls:

    deliveries += 1

    if ball == "Wd" or ball == "Nb":
        over_runs += 1
        total += 1

    elif ball == "W":
        wickets += 1
        legal_balls += 1

    else:
        runs = int(ball)
        over_runs += runs
        total += runs
        legal_balls += 1

    if legal_balls == 6:
        print(f"Over {over}: {over_runs} runs, Score {total}/{wickets}")

        over += 1
        over_runs = 0
        legal_balls = 0
        deliveries = 0

if deliveries > 0:
    print(f"Over {over} ({legal_balls} balls): {over_runs} runs, Score {total}/{wickets}")