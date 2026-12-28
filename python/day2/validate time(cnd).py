time = input("Enter time (HH:MM): ")
parts = time.split(":")
if len(parts) == 2 and len(parts[0]) == 2 and len(parts[1]) == 2:
    hour = int(parts[0])
    minute = int(parts[1])

    if hour >= 0 and hour <= 23 and minute >= 0 and minute <= 59:
        print("Valid Time")
    else:
        print("Invalid Time")
else:
    print("Invalid Time")
