#Python Basics – Practical Programs
#Q1. Print a multi-line string (Twinkle poem style indentation)

print("Twinkle, twinkle, little star,")
print("    How I wonder what you are!")
print("Up above the world so high,")
print("        Like a diamond in the sky.")

#Q2. Print the Python version
import sys

print(sys.version)

#Q3. Display current date and time
import datetime     #python build in module
now = datetime.datetime.now()     #datetime- module #datetime- class inside the module
print(datetime.datetime.today())
print(now)      #now() --module that retuen current date and time 


#Q4. Accept first and last name and print in reverse order
first_name = input("Enter First name: ")
last_name = input("Enter last name: ")
print(last_name, first_name)

#Q5. Accept filename and print only its extension
filename = input("Enter filename: ")
extension = filename.split(".")    #split() ---- divide string into multiple parts
                                   #
print(extension[-1])
print(extension)

#Q6. Display first and last colors by given list
color_list = ["Red" , "Green" , "White" , "Black"]
print(color_list[0])
print(color_list[-1])

#Q7. Display exam schedule
exam_date = (11, 12, 2014)
print(exam_date[0])
print(exam_date[1])
print(exam_date[2])
exam_date = (11, 12, 2014)
print(exam_date[0], "/", exam_date[1], "/", exam_date[2])

#Q8. Print personal details
name = input("Enter a name: ")
age = int(input("Enter a age: "))
adress = input("Enter a adreess: ")
print(name, age , adress)
print("Name:", name)
print("Age:", age)
print("Address:", adress)

#Q9. Print without newline   use = end=" "
print("hello World")
print("Hello", end=" ")
print("World")

#Q10. Convert string into number

number = "25"
print(type(number))
y = int(number)
print(y)
print(type(y))

#Q11. Print documentation of a built-in function
help(abs)
print(abs.__doc__)

#Q12. Print a multi-line here-document string without extra escaping.
# 1. Normal method (without triple quotes)
message = "Hello\nWelcome to Python\nI am learning Python"
print(message)

#2. Triple quotes method
message = """Hello
Welcome to Python
I am learning Python"""

print(message)