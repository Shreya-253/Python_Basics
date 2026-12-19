# date type
text="apple"
number1= 23
decimal = 23.5
has_money = True
grade = (9.0,8.7,6.8,9.8) # tuple
unique={1,2,3,4,5,4,6} #set ( can't have same numbers)

# type contractor:
number="100"
print(50+float(number))

# function :
def add(a:float,b:float) -> float:
    print(f"adding:{a}+{b}")
    return a+b
print(add(10,20))
print(add(34,32))

def greet(name, greeting ):
    print(f"{greeting},{name}!")
greet("shreya","hello")

names: list[str]=["shreya","aaradhya","minion"]

# loops :
for name in names:
    print(f"hello,{name}")
    
i: int=0
while i<3:
    print(i)
    i += 1

# chatbot using conditional statement :
print(" Wellcome to mini chatbot ")
bot_name="bob"
print(f"hello my name is {bot_name}! , how can help u today? ")
while True:
    user_input: str= input("you: ").lower()

    if user_input in ["hi","hello"]:
        print(f"{bot_name}: hello!")
    elif user_input in ["bye","goodbye"]:
        print(f"{bot_name}: bye! have nice day ")
        break
    elif user_input in ["+","add"]:
        print(f"{bot_name}:please enter numbers for calculation")
        try:
            num1=float(input("first number:"))
            num2=float(input("second number:"))
            print(f"{bot_name}: the sum is {num1+num2}")
        except ValueError:
            print(f"{bot_name}:Oops! that that an number stupid!")
    else:
        print(f"{bot_name}:my mistake can't understand input , please try again!")        
    


    









