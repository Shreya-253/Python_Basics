print("Exercise 1 — Positive, negative or zero")
number=-3

if number>0:
    print("number is positive")
elif number<0:
    print("number is negative")
else:
    print("number is zero")

print("Exercise 2 — Even or odd")

number1 = 167

if number1 %2 ==0:
    print("given number is even")
elif number1 %2 !=0:
    print("given number is odd")

print("Exercise 3 — Grade calculator")

marks = 75

if marks>=90 and marks<=100:
    print("A")
elif marks>=75 and marks<=89:
    print("B")
elif marks>=60 and marks<=74:
    print("C")
elif marks>=35 and marks<=59:
    print("D")
else:
    print("Fail")