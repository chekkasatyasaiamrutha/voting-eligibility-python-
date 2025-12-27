from datetime import date

dob_year = int(input("Enter your birth year: "))
current_year = date.today().year

age = current_year - dob_year

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
