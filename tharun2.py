def calculate_room_rent(hours):
    if hours <= 0:
        print("Error: Hours must be greater than zero.")
    elif hours <= 2:
        rent = 300
        print(f"Usage Duration: {hours} hours")
        print(f"Total Room Rent: Rs.{rent}")
    elif hours <= 5:
        rent = 600
        print(f"Usage Duration: {hours} hours")
        print(f"Total Room Rent: Rs.{rent}")
    else:
        rent = 1000
        print(f"Usage Duration: {hours} hours")
        print(f"Total Room Rent: Rs.{rent}")


hours = float(input("Enter room usage duration in hours: "))

calculate_room_rent(hours)