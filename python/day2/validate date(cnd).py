date = input("Enter date (DD/MM/YYYY): ")
parts = date.split("/")
if len(parts) == 3:
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    if month >= 1 and month <= 12 and year > 0:
        if month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                max_days = 29
            else:
                max_days = 28
        elif month == 4 or month == 6 or month == 9 or month == 11:
            max_days = 30
        else:
            max_days = 31

        if day >= 1 and day <= max_days:
            print("Valid Date")
        else:
            print("Invalid Date")
    else:
        print("Invalid Date")
else:
    print("Invalid Date")
