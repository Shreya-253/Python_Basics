# python syntax:
# print("hello world")
# print(" i am shreya")
# print(2+3)

# variable :
# name ="shreya" 
# age=18
# print(name)
# print(age)

# # datatypes:
# age2=18                        # integer
# Cgpa=9.01                     # float
# name2="shreya"                 # string
# is_student= True              # bool ("T" capital)
# marks1=[10,20,30]              # list(mutable)
# kids=("shreya","om")          # tuple(immutable)
# set={10,20,30}                # set
# students= {"name":"shreya"}   # dict(key-value)

# #type():
# print(type(age2))
# print(type(name2))
# print(type(marks1))

# # input():
# age3 = int(input("Enter your age: "))
# print(age3 + 1)

print(" Exercise1:(basic)")

name3 = "shreya"
CollegeNeame = "JSPM"
CurrentYear = 2026
Goal = "become an devloper"
language = "python"
print(name3)
print(CollegeNeame)
print(CurrentYear)
print(Goal)
print(language)

print(" Exercise2:(data type)")
age4 = 18
grade = 9.09
string = "data"
decision = True
numbers = [10,20,30,40,50]
print(type(age4))
print(type(grade))
print(type(string))
print(type(decision))
print(type(numbers))
print(age4)
print(grade)
print(string)
print(decision)
print(numbers)

print("Exercise3:(Arithmetic calculator)")
a = 4
b = 6
add= a+b
mul=a*b
div=a/b
sub=a-b
power = a**b
reminder=a%b
floor_division =a//b

print(f"addition :{add}")
print(f"subtraction:{sub}")
print(f"multiplication:{mul}")
print(f"division:{div}")
print(f"power:{power}")
print(f"reminder:{reminder}")
print(f"floor_division :{floor_division }" )

print("Exercise4:(Comparison and logical operators)") 

a=25
b=15
if a>b:
    print("a is greater ")
if a==b:
    print(" a and b are equal")
if a>10 and b>10:
    print(" a and b are greater then 10")
if a<10 or b>10:
    print("At least one number is greater than 10")
print(not a==b)

print("Exercise5:(student marks calculator)")

marks = {
    "Maths": 85,
    "Physics": 90,
    "Chemistry": 78,
    "Computer Science": 95,
    "English": 82
}

total = sum(marks.values())

average = total / len(marks)

highest = max(marks.values())

lowest = min(marks.values())

percentage = (total / 500) * 100

print("Student Marks Report")
print("--------------------")

print(f"Total Marks: {total}/500")
print(f"Average Marks: {average}")
print(f"Highest Marks: {highest}")
print(f"Lowest Marks: {lowest}")
print(f"Percentage: {percentage}%")

