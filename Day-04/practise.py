# Python Conditional Problems !
# ====================================================


# Q1 - Accept Two numbers and print the greatest between them
    # Solution
print("Enter Numbers To Find The Greatest One !")
Number_A = int(input("Enter Number A : "))
Number_B = int(input("Enter Number B : "))
if Number_A > Number_B:
    print(f"{Number_A} is Greatest")
elif Number_A == Number_B:
    print(f"{Number_A} is Equal to {Number_B}")
else:
    print(f"{Number_B} is Greatest")
    
# =======================================================

# Q2 Accept the gender from the user as char and print the respective greeting message
# ex- Good morning Sir (on the basis of gender)
# code - 

User_Gender = input("Please Enter your gender (M/F) only  : ")
if User_Gender == "M" or User_Gender == "m" or User_Gender == "Male":
    print(f"Good Morning Sir !")
elif User_Gender == "" or User_Gender != "M" or User_Gender != "m" or User_Gender != "Male":
    print(f"Not allowed !")
else:
    print(f"Good Morning Madam !")
    
# =============================================================
# Q3 Accept an integer and check whether it is a even number or odd
#code :- 

accepted_number = int(input("Enter a number :- "))
if accepted_number % 2 == 0:
    print("Even Number !")
else:
    print("Odd Number !")
    
# ==============================================================

# Q4 Accept a year  and check if it is a leap year or not (google to find out what is a leap year)

year = int(input("Enter Year : "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")