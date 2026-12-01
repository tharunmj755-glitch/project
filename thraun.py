def calculate_consultation_fee(age):
    if age < 0:
        print("Error: Age cannot be negative.")
    elif age < 12:
        fee = 100
        print(f"Patient Age: {age}")
        print(f"Consultation Fee: Rs.{fee}")
    elif age <= 59:
        fee = 200
        print(f"Patient Age: {age}")
        print(f"Consultation Fee: Rs.{fee}")
    else:
        fee = 120
        print(f"Patient Age: {age}")
        print(f"Consultation Fee: Rs.{fee}")


age = int(input("Enter patient's age: "))

calculate_consultation_fee(age)