# #function definition
# def greet():
#     print("Hello, Student!")

# #unction invocation or calling 
# greet()


# Parameters and arguments
# def student_info(name, age, gender):
#     print(f"Dear {name} you have been admitted successfully because you met the {age} and {gender} requirement. ")
    
# # function invocation or calling
# student_info("Spencer","22","male")

# def add(val1=23, val2=9):
    
#     results = val1 + val2
#     return results
# print(add())


# overriding the inital argument
# print(add(val1=100, val2=20))

#positional and keyword argument 

# def student_info(name, age, level):
#     return f"My name is {name},I am {age} years old, I am in {level} level"

# print(student_info("James",23,"300"))


# cbt_test = [
    
#     {"Q:": "What is the capital of Nigeria?",
#     "Options:": ["Lagos", "Abuja", "Port Harcourt", "Kano"],
#     "A:": "Abuja"},
#     {"Q:": "What is the capital of Ghana?",
#     "Options:": ["Accra", "Kumasi", "Tamale", "Cape Coast"],
#     "A:": "Accra"},
#     {"Q:": "What is the capital of France?",
#     "Options:": ["Paris", "Lyon", "Marseille", "Nice"],
#     "A:": "Paris"},
#     {"Q:": "What is the capital of Italy",
#     "Options:": ["Rome", "Milan", "Naples", "Turin"],
#     "A:": "Rome"},
#     {"Q:": "What is the capital of Egypt?",
#     "Options:": ["Cairo", "Alexandria", "Giza", "Luxor"],
#     "A:": "Cairo"}
# ]
# for question in cbt_test:
#     print(question["Q:"])
#     for option in question["Options:"]:
#         print(option)
#     user_answer = input("Enter your answer: ")
#     if user_answer == question["A:"]:
#         print("Correct!")
#     else:
#         print("Incorrect. The correct answer is:", question["A:"])
# Score = 0     
# import time      
# for index, quest in enumerate(cbt_test):
#     print(f"{index + 1}. {quest['Q:']}")
#     for opt in quest["Options:"]:
#         print(opt)
        
#     user_opt = input("Enter your answer: ")
#     if user_opt == quest["A:"]:
#         print("Correct!")
#         Score+=5
#         time.sleep(3)
#     else:
#         print("Incorrect.")
        
# print(f"Your final score is: {Score}")    


#parametized and unparametized function

#parametized
# def item_price(item_name, price, quantity):
#     return f"The price of {item_name} is ${price*quantity}."

# print(item_price("a car", 200, 20))

#unparametized
# def message():
#     return "My name is Catalyst, I am a Python Developer."

# print(message())

# Variable scope (local and global)
# def my_school():
#     school_name= input("Enter the name of your school: ").capitalize()
#     address = input("Enter your school address: ").capitalize()
#     return f"The name of my school is {school_name}, located at {address}"


# print(my_school())


#Global variable
# school_name= input("Enter the name of your school: ").capitalize()
# def my_school():
#     address = input("Enter your school address: ").capitalize()
#     return f"The name of my school is {school_name}, located at {address}"


# print(my_school())

# def name():
#     return school_name

# print(name())

# Total_price = 0
# def my_item(name, price):
#     # global Total_price
#     Total_price+=price
#     return f"The total price of {name} is {Total_price}"

# print(my_item("Apple", 300))



#Advanced Function Concepts
#   *args and **kwargs

#   *args

# Total_price = 0
# def price_phone(*price):
#     global Total_price
#     for p in price:
#         Total_price+=p
#     return Total_price

# price_phone(200, 300, 400, 500)
# print(Total_price)

# number = [10,12,3,9,25,50]
# total_num = 0
# def Add(*num):
#     global total_num
#     for i in number:
#         total_num+=i
        
#     return total_num

# print(Add(number))

# def student_info(**student):
#     for k,v in student.items():
#         return k

# print(student_info(name="john",age=20,gender="others",department="Data Analysis",matric_num=20260081))


# list_num = [10,20,30,40]
# new_list = []
# square = lambda num: num**2
# for a in list_num:
#     n=square(a)
#     new_list.append(n)

# print(new_list)

#Filter function
numbers = [1,2,3,4,6,45,79,99,100]
even = list(filter(lambda x: x%2==0, numbers))
print(even)
