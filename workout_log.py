exercise = []

while True:
    print("1.Add workouts 2.Veiw workouts 3.Quit")
    choice = input("choose:")

    if choice == "1":
        name = input("enter exerice name:")
        reps = int(input("exercise reps:"))
        exercise.append({"name":name,"reps":reps})

    elif choice == "2":
        for items in exercise:
            print(items["name"],"-",items["reps"])
    elif choice == "3":
        break