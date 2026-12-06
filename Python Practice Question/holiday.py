date = input()

day = int(date[:2])
month = int(date[3:])

months = [31, 28, 31, 30, 31, 30,
          31, 31, 30, 31, 30, 31]

weekdays = [
    "Thursday", "Friday", "Saturday",
    "Sunday", "Monday", "Tuesday", "Wednesday"
]

if month < 1 or month > 12:
    print("Invalid Date")

elif day < 1 or day > months[month - 1]:
    print("Invalid Date")

else:
    day_number = day

    for i in range(month - 1):
        day_number += months[i]

    weekday = weekdays[(day_number - 1) % 7]

    if weekday == "Saturday" or weekday == "Sunday":
        print(weekday, "Day", day_number, "Holiday")
    else:
        print(weekday, "Day", day_number, "Working")