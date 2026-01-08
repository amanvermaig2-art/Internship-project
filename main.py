# Simple Student Marks Calculator

name = input("Enter student name: ")

marks1 = int(input("Enter marks for Subject 1: "))
marks2 = int(input("Enter marks for Subject 2: "))
marks3 = int(input("Enter marks for Subject 3: "))

total = marks1 + marks2 + marks3
average = total / 3

print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 40:
    print("Status: Pass")
else:
    print("Status: Fail")
