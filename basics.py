# print("Hello World")

# a=12
# if a>34:
#     print("Hello")
# else:  
#     print("Bye")

#data types: int, float, str, bool

# a=3
# b=3.0
# c='oyo'
# d=True
# e='23'


# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

#type conversion or type casting

# print(float(a))
# print(int(b))
# print(int(a))
# print(int(e))
# print(float(e)) 

#1.Arithmetic operators (+.-,*,/,%,//,**)

# val1 = 12
# val2 = 3

# print("Add:",val1 + val2)
# print("Sub:",val1 - val2)
# print("Mul:",val1 * val2)
# print("Div:",val1 / val2)
# print("Floor",val1 // val2)
# print("Mod:",val1 % val2)
# print("Exp:",val1 ** val2)

#2.Assignment operators (=,+=,-=)
#example

# a=90

# a+=5 #a=a+5
# print(a)
# a-=10 #a=a-5
# print(a)

#3.comparison operators (==,>,<,>=,<=,!=)

# val1=14
# value2=20
# value3=20

# print(val1==value2)
# result = val1 == value2
# print(result)
# print(value2>val1)
# print(value2>val1)
# print(value2<=val1)
# print(value2!=val1)
# result2 = (val1<value2) == (value3>value2)
# print(result2)


#4.logical operators (and, or,not)

# result2= (val1<value2) and (value3>value2)
# result2= (val1<value2) or (value3>value2)
# print(result2)


# if val1 is not value2:
#     print("greater")

# else:
#     print("less")


#5.Membership operators(in,not in)

# list_fruits = ["Apple","Banana","Orange","Mango"]

# if "Mango" in list_fruits:
#     print("Present")

# else:
#     print("Absent")


# if "Cherry" not in list_fruits:
#     print("Absent")

# else:
#     print("Present")

#6. Identity Operators(is)
# value2 = 20
# value3 = 20
# print(value2.bit_count)
# print(value3.bit_count)
# print(value2 is value3)

# list1 = [1, 2, 4, 5]
# list2 = [1, 2, 4, 5]

#print(list1 is list2)
# print(list1.pop)
# print(list2.pop)


# student_name = input("Enter your full name:")
# print("Your full name is "+ student_name)

#string indexing and slicing
# Creating and Accessing Strings
# message = "I am a python programmer."
# print(type(message))

# string indexing and slicing
# print(message[3])  # Output: 'm'
# print(message[5])  # Output: 'a'
# print(message[0:5])  # Output: 'I am '
# print(message[7:13])  # Output: 'python'
# print(message[:5])  # Output: 'I am '
# print(message[7:])  # Output: 'python programmer.'
# print (message[-1])  # Output: '.'
# print (message[::2])  # Output: '.'


# common string methods
# print(message.capitalize())  # Output: 'I am a python programmer.'  
# print(message.upper()) # Output: 'I AM A PYTHON PROGRAMMER.'
# print(message.lower()) # Output: 'i am a python programmer.'
# print(message.count('e'))
# print(message.center(50))
# print(message.encode)

#How format string using .format

# name = input('Enter your name: ')
# age = input('Enter your age: ')

# new_info = "Mr {} is {} years old.".format(name,age)
# print(new_info)


#How to format a string with percentage %
# name = input('Enter your name: ')
# age = input('Enter your age: ')

# new_info = "Mr %s is %d years old."%(name,age)

# print(new_info)

#String formatting (f-strings)
# print(f"Mr. {name} is {age} years old.")

#String concatenation
#concat using comma
# print("Mr", name, "is", age, "years old.")

#concat using plus
# print("Mr " +name+ " is     " + age + "years old.")


#Control Flow

# age = 25
# if age>18:
#     print('eligible')
# else:
#     print('not eligible')
    
# item_name = input('Enter the name of the item:').capitalize()

# if item_name == 'Apple':
#     print(f"My first choice is {item_name}")
    
# elif item_name == 'Banana':
#     print(f"My second choice is {item_name}")
# elif item_name == 'Orange':
#     print(f"I will buy {item_name}")
# else:
#     print('Not available.')

# Nested Conditionals

# nationality = input("Enter your USSD code: ")
# # age = int(input("Enter your age: "))
# # state = input("Enter your state of origin: ")

# if nationality == "*312#":
#     print("USSD Successful")
    # if state == "Oyo":
    #     print("I am an oyo indigene")
        
    #     if age >= 18:
    #         print("You are eligible to vote")
    
    #     else:
    #         print("Not eligible to vote")  
        
    # else:
    #     print("I am not an oyo indigene")

# else:
#     print("You are not a Nigerian")


# else:
#     print("Error: Invalid USSD code. Please try again.")

#Ternary (conditional) expressions
# my_number = "even" if 10%2==0 else "odd"
# print(my_number)

#Loops and iteration

# 1. for loops and range()

# for num in range(1001):
#     print(num)
        
# my_list = ["Apple","Banana","Mango","Cherry"]

# for fruit in my_list:
#     if fruit == "Banana" or fruit == "Orange":
#         continue
    # print(fruit)

#2. while loop

# x = 1
# count = 0
# while x < 10:
#     print(x)
#     count += 1
#     print(count)

# Nested loops
# for i in range(3):
#     for x in range (2):
#         print(i, x)
        
        
# x = 0
# while x < 3:
#     j = 0
#     while j <2:
#         print(x,j)
#         j+=1
        
#     x+=1

# import time
# x=0
# while x<10:
#     print(x)
#     time.sleep(3)

