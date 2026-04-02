#Lists and Tuples

# creating a list python data type
# My_list = []
# my_list2 = list(())
# print(type(my_list2))

student_name = ["Spencer","Victory","Lekan","Daniel","Tolu","OGE"]
# print(student_name[1])
#list methods (append, extend, insert, remove)
student_name2 = ["Josh1", "Josh2"]
# student_name.append("Joshua1")
# student_name.append("Joshua2")
# for name in student_name2:
#     student_name.insert()

# print(student_name)

# student_name.insert(2, "Anita")
# student_name.insert(3, "Cata")
# student_name.insert(4, "Odeole")
# student_name.extend("Eddy")
# student_name.remove("Tolu")
# print(student_name.count("Tolu"))
# student_name3 = student_name.__add__(student_name2)
# print(student_name3)

#List comprehensions

# student_info = [["Victory","Osun","cyber"],["Spencer","Edo","computer science"],["Ogechukwu","Anambra","data science"]]
# print(student_info[1][0])

# for student in student_info:
#     print(student)
    
# for name, state, department in student_info:
#     print(name)

# for _, state, _ in student_info:
#     print(state)


#tuples and immutablity
# my_tuple = ()
# my_tuple2 = (())
# my_tuple3 = tuple([])

# student_name = ("Spencer","Victory","Lekan","Daniel","Tolu","OGE")
# student_name[1] = "Anita"
# print(student_name)

#tuple methods
# print(student_name.count("Spencer"))
# print(student_name.index("Lekan"))
# print(student_name.__getitem__(1))
# print(student_name.__len__())

# new_student = list(student_name)
# new_student[2]= "Anita"
# print(new_student)

# print("""
#         1. Add
#         2. Sub
#         3. Mult
#         4. Div
#         5. Exp
#         6. exit
#     """)
# user_choice = input("Enter your choice: ")
# if user_choice == '1':
#     val1 = int(input("Enter val1: "))
#     val2 = int(input("Enter val2: "))
#     sum = val1 + val2
#     print(sum) 
    

# Dictionaries and Sets
# Dictionary creation and manipulation
#Dictionary method
#Nested data structures
#Sets and set operations

student_info = {"Name":"Ade","matric_no":"2025000879","gender":"Male","Age":22}
# print(student_info["matric_no"])
# student_info["Age"]=25
del student_info["Age"]

# print(student_info)


students_info={}

# students_info["department"]="MLS"
# students_info["name"]="Osupa"

# print(f"Dear {students_info['name']}, from {students_info['department']}department, you are hereby suspended")

# name=input("enter your name: ").lower()
# matric_no = int(input("enter your matric number: "))
# new_user={"name":name,"matric_no":matric_no} 

# students_info.update(new_user)

# print(students_info)


#Dictionary methods
# 1. update
# for name in student_info.items():
#     print(name)
    
# for k,v in student_info.items():
#     print(v)



# python_students_food = {"Micheal":"Eba",
#                         "Victor":"Rice",
#                         "Grace":"Spaghetti",
#                         "Ola":"Amala",
#                         "Tolu":"Beans",
#                         "Lekan":"Semo"
#                         }
# for name, best_food in python_students_food.items():
#     print(f"{name}'s favourite food is {best_food}")
    

# nested dictionary
# car1 = {"brand":"BMW", "color":"black","speed":"190mph","edition":"2025"}
# car2 = {"brand":"Totoya", "color":"red","speed":"117mph","edition":"2021"}
# car3 = {"brand":"Suzuki", "color":"blue","speed":"124mph","edition":"2019"}
# car4 = {"brand":"Porsche", "color":"grey","speed":"194mph","edition":"2025"}
# car5 = {"brand":"Ferrari", "color":"white","speed":"211mph","edition":"2025"}

# garage = [car1, car2, car3, car4, car5]

# print(garage)
# for brand in garage:
#     print(brand['brand'])

set1 = {}
set2 = set()
set3 = set([])

list_food = {"fufu","rice","beans","pasta","moi moi","fufu","rice"}
list_food2 = {"fufu","rice","beans","pasta","eba","amala","dodo"}
# for food in list_food:
#     print(food.capitalize())
# print(list_food)
# print(list_food[2])

#set methods
# list_food.add("Garri")
# print(list_food)
# print(list_food.difference(list_food2))
# print(list_food2.difference(list_food))
# print(list_food2.intersection(list_food))
# print(list_food.intersection(list_food2))
# print(list_food.union(list_food2))
# print(list_food.isdisjoint(list_food2))
# print(list_food.issubset(list_food2))
# print(list_food.issuperset(list_food2))

new_food = []
for name in list_food:
    if name == "rice" or name == "beans":
        new_food.append(name.upper())
    else:
        new_food.append(name)


print(new_food)