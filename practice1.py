#1. Print your name, age and university name.
name = input("Enter your name: ")
print(name)
age = int(input("Enter your age: "))
print(age)
university = input("Enter your university: ")
print(university)


#3. Take a user's name and display a welcome message.
name1 = input("Enter name: ")
print("Welcome ", name1, "!")

#4. Take three numbers and print their average.
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
num3 = int(input("Enter num3: "))
average = (num1+num2+num3)/3
print("The average is: ", average)


#5. Take length and width and calculate the area of a rectangle.
length = float(input("Enter length: "))
width = float(input("Enter width: "))
area = length*width
print("The area is: ", area)


#. Take a user's birth year and calculate their approximate age.
birthYear = int(input("Enter current year: "))
currentYear = int(input("Enter current year: "))
yourAge = currentYear-birthYear
print("Your age is: ", yourAge)

#Store your first name and last name in separate variables and combine them.
name2 = "Joysree"
name3 = "Das"
print(name2, name3)

#Swap two variables using a third variable.
a = 2
b = 3
c = a
a = b
b = c
print("The a is: ",a)
print("The b is: ",b)

#Swap two variables without using a third variable.
u = 2
v = 5
u,v = v,u
print("After swapping: ")
print("u is", u)
print("v is: ",v)

#Calculate total cost using price and quantity.
price = 22.3
quantity = 45
totalCost = price * quantity
print(totalCost)


#Create one variable of int, float, str and bool type.
h = 4
t = 5.5
varsity = "national"
handicape = False


#Print the data type of five different variables using type()
print(type(h))
print(type(t))
print(type(varsity))
print(type(handicape))



#Take an integer input and check its data type.
g = int(input("Enter g: "))
print(g)
print(type(g))


#Create a variable with True and print its type.
isMarried = True
print(type(isMarried))