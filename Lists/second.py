# thislist = [" apple", "banana", "cherry"]

# print(thislist)



# # I want to change the item within the list 

# thislist[1] = "NIELIT"

# print(thislist)




# thislist = ["apple", "banana", "cherry", "apple", "cherry"]
# # I have taken the range to change the value 

# thislist [2:4] = ["NIELIT", "haridwar"]

# print(thislist)


# insert()  you can change the item within the list.

# items = ["apple", "banana", "cherry", "apple", "cherry"]

# items.insert(2, "Students")

# print(items)



# Adding an item within the list 
# append() 

# items = ["apple", "banana", "cherry", "apple", "cherry"]

# items.append("NIELIT")


# print(items)


# extend() 

# items = ["apple", "banana", "cherry", "apple", "cherry"]

# students = [" Anshul", "Plaksha"]
# # its important -
# items.extend(students)
 
# print(items)

# thislist =  ["apple", "banana", "cherry", "apple", "cherry"]
# # if you are adding any iterable to the list then it will be simply appended. 
# thislist1 = ("A", "B", "C")

# thislist.extend(thislist1)
# print(thislist)



# Removing the list items 
# REMOVE 
# thislist = [ "Haridwar", "Lucknow", "Chennai", "Bengaluru"]


# thislist.remove("Lucknow")

# print(thislist)


# POP method

# thislist = [ "Haridwar", "Lucknow", "Chennai", "Bengaluru"]


# thislist.pop(2)

# print(thislist)

# Del method
# thislist = [ "Haridwar", "Lucknow", "Chennai", "Bengaluru"]
# del thislist[1]
# print(thislist)


# clear method

# thislist = [ "Haridwar", "Lucknow", "Chennai", "Bengaluru"]
# thislist.clear()
# print(thislist)





# Looping through a list  
# using the for loop 
# thislist = ["apple", "banana", "cherry"]
# for x in thislist:
#     print(x)


#  while loop 
# thislist = ["apple", "banana", "cherry"]
# i = 0 

# while i< len(thislist) :
#     print(thislist[i])
#     i = i +1
    
# # IMPORTANT SYNTAX
# NewList = ["apple", "banaana", "cherry"]
# [print(x) for x in NewList]

# WHAT DO YOU MEAN BY THE LIST COMPREHENSIONS
# newlist = [expression for item in iterable if condition == True]


# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# NewList = [x for x in fruits if "a" in x]

# print(NewList)


# SORTING OF THE LIST 


thislist = ["Banana", "Cherry", "Apple", "Mango"]
thisnumbers = [2,5,4,1,3]
thisnumbers.sort()
print(thisnumbers)
# thislist.sort()

# print(thislist)