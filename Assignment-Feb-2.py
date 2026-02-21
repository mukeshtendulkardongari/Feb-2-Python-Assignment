# 1. Swap Without Temporary Variable

# Given two integers a and b, swap their values using only operators (no third variable allowed).
# Print the values after swapping.

a=10
b=12

a=a+b
b=a-b
a=a-b

print("After Swapping a:",a)
print("After Swapping b:",b)

# OUTPUT:
# After Swapping a: 12
# After Swapping b: 10

# 2. Even–Odd Without Modulus

# Given an integer n, determine whether it is even or odd without using the modulus (%) operator.
# Use only operators and conditional logic.

a=11

if (a&1)==0:
    print("Even")
else:
    print("Odd")

# OUTPUT:
# Odd

# 3. Maximum of Three Using Operators

# Given three integers a, b, and c, find the largest number using comparison and logical operators only.
# Do not use built-in functions.

a,b,c=10,34,32

if a>b and a>c:
    print("a is largest")
elif b>a and b>c:
    print("b is largest")
else:
    print("c is largest")

# OUTPUT:
# b is largest

# 4.. Salary Deduction Calculator

# An employee’s salary depends on:

# Base salary

# Tax deduction (10%)

# Insurance deduction (5%)

# Use arithmetic operators to calculate the net salary and determine:

# “High Income” if net salary ≥ 50,000

# Otherwise “Standard Income”

base_salary=int(input("Enter salary:")) 

tax_ded=(base_salary*10)/100
insurance_ded=(base_salary*5)/100

deductions=tax_ded+insurance_ded

net_salary=base_salary-deductions

print("Net Salary",net_salary)
if net_salary>=50000:
    print("High Income")
else:
    print("Standard Income")

# OUTPUT:
# Enter salary:54000
# Net Salary 45900.0
# Standard Income
