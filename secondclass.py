# # # variables 
# # # Global variables and local variables. 
# # # what are the functions 


# # # global variables

# # # x = " Hello students"

# # # def myFunc():
# # #     print("this is my print statement within the function:", x)


# # # myFunc()


# # # # Global Variable 
# # # x = " This is NIELIT haridwar Centre"

# # # def myFunc():
# # #     # Local Variable
# # #     x = " This center is fantastic"
# # #     print(" This is the print statement within the function:", x)
    

# # # myFunc()

# # # print("This is the print statement outside the function:", x)




# # # the keyword is == GLOBAL 
# # def myfunc():
# #     # global word here -- it will convert it to the global varibale 
# #     global x
# #     x =" NIELIT haridwar"
# # myfunc()
# # print("This is the print statement outside the function:", x)



# # ======================Data types in  the Python =====================

# # text type : String
# # numeric type : int, float, complex
# # mapping type : dict
# # sequece type : list , tuple , range, 
# # set type : set, frozenset.
# # boolean type : bool 
# #  Binary type: bytes, byteaary,
# #  None type: None Type. 


# x = " Hello students " #string data type 
# x = 20 #integer data type
# x = 20.4 #float data type
# x =  2 + 0j #complex data type

# x = [ " apple ", "banana", "grapes"] # list data type
# x = ( " apple ", "banana", "grapes") # tuple data type
# x = {" name " : " NIELIT haridwar", " location": " Haridwar ", " Phone No ": "9826486155 "} #dictionary data type 
# x  = True  # boolean data type
# x = False # boolean data type 
# x = None # none data type

# # x = 5 
# # print(x)

# # # to get the type of any data type you may use the type() function. 
# # print(type(x))


# Data types = NUMBERS , INT, FLOAT, COMPLEX

# x = 20 
# y = -39888888.5
# z = -398444747488888.5

# print("The value of x is", x)
# print(" The value of Y is", y)
# print(" The value of z is", z)

# print("The type of x is", type(x))
# print("The type of y is", type(y))
# print("The type of z is", type(z))




# type conversion 


# x = 1 
# print(" The value of x is", x)
# print(" The type of x is", type(x))


# a = float(x)
# print(" The value of a :",a )
# print(" The type of a is", type(a))



import random 
print(random.randint(1, 100))
