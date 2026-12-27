#first code in python/output in python
print("Hello World!")
print("Joysree Das..")
print("Apna College.")

#to print in different line
print("My name is joysree Das.")
print("My age is 23.")

#to print into the same line
print("My name is joysree.", "My age is 23.")

#we can also print number in python as an integer not a string
print(23)
print(25)
print(23+25)

#number as a string
print("23")
print("25")
print("23+25")


#variables in python
name = "Joysree"
age = 23
price = 99.5

print("My name is: ", name)
print("My age is: ", age)
print("The price is: ", price)


#Data types in python
name1 = "joysree"
name2 = 'das'
name3 = '''oishee'''
age1 = 23
price1 = 45.6
old = False
a = None

print(type(name1))
print(type(name2))
print(type(name3))
print(type(age))
print(type(price1))
print(type(old))
print(type(a))


#print sum of 2 numbers
num1 = 90
num2 = 89
sum = num1+num2
print("The sum is: ",sum)

#operators in python

#arithmetic operator
x = 5
y = 4
print("The plus operator: ", x+y)
print("The minus operator: ", x-y)
print("The multiplication operator: ", x*y)
print("The division operator: ", x/y)    #it always provides a float value
print("The modulo operator: ", x%y)
print("The power operator: ", x**y)    #it means x to the power y(x^y)


#relational operator
u = 10
v = 20
print(u == v)
print(u != v)
print(u >= v)
print(u > v)
print(u <= v)
print(u < v)


#assignment operator
num3 = 10
num3 += 5  #or num3 = num3+5
print(num3)

num4 = 40
num4 -= 10
print(num4)

num5 = 50
num5 /= 25
print(num5)

num6 = 2
num6  *=4
print(num6)

#logical operator
val1 = 20
val2 =60

print("The not operator", not True)
print("The not operator", not False)
print("The not operator", not (val1 == val2))
print("The and operator", True and True)
print("The and operator", (val1 == val2) and (val1 != val2))
print("The or operator", True or False)
print("The or operator", (val1 == val2) and (val1 > val2))


#type conversion in python 
# it is automatically done by the interpreter

val3 = 2
val4 = 3.5
sum1 = val3+val4
print(sum1)


#type casting in python  (type casting only works in the case of numbers)
val5 = "2"
val6 = 3
val7 = int(val5)
sum2 = val6+val7
print(sum2)

val8 = float("7")
val9 = 45
sum3 = val8+val9
print(sum3)

#input in python
input("Enter your name: ")

#in python the input statement by default prints a string
age10 = input("Enter your age: ")
print("You entered: ", age10)
print(type(age10))


#practice questions

#write a program to input 2 numbers and print their sum
number1 = int(input("Enter number1: "))
number2 = int(input("Enter number2: "))
sum5 = number1 + number2 
print("The sum is: ", sum5)


#write a program that takes a side of a square and prints its area
side = float(input("Enter side: "))
area = side*side   #or(side**2)
print("The area is: ",area)

#write a program that to input 2 floating point numbers and print their average
number4 = float(input("Enter num: "))
number5 = float(input("Enter num: ")) 
average = (number4+number5)/2
print("The average is: ", average)


#enter 2 numbers t and f if t is greater than f then print true otherwise false
t = int(input("Enter t: "))
f = int(input("Enter f: "))
print(t>=f)