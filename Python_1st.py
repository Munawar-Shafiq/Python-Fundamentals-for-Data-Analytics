# My First Pyton Program
print("I learn Python")

#Vaiable

name = "Munawar"
Age = 26
print("welcom",name,"bhai")
print("I",Age,"years old", type(name))

# String
name = "munawar" 
print("name :",name,type(name))

# int
x = 26
print("x is",x,type(x))

# float
y = 26.6
print("y is",y,type(y))

# Boolian
is_paas = True
print("is_pass is",is_paas,type(is_paas))

#List

m = [12,34,56,78,90,]
print("m is",m,type(m))

# tuple
v = (12,34,5,67,77)
print("v is",v,type(v))

# Dictionary
b = {"Name":"Munawar","Age":26,"Status":"Analyst","Status":"Analyst"}
print("b is",b,type(b))

# sets
a = {1,4,23,4}
print("a is",a,type(a))

# range

c = range(1,11)
print("c is",list(c),type(c))

# Arithmatic opration

x = 12
y = 23
c = x+y
print(c)

x = 12
y = 23
c = x*y
print(c)

x = 12
y = 23
c = x/y
print(c)

x = 12
y = 23
c = x-y
print(c)

x = 2**6
print(x)

# Logical operator

x = 23
y = 45
a = 12
c = 67
print(x>y and a<c)

x = 23
y = 45
a = 12
c = 67
print(x>y or a<c)

# comparison operator
x = 23
y = 45
a = 12
c = 67
print(x>y)

x = 23
y = 45
a = 12
c = 67
print(a<c)

x = 23
y = 45
a = 12
c = 67
print(a<c)

# Membership operator
print("CHECK 'M' In 'mumawar':",'m' in 'munawar')


# Assignment Operator
# 1. Assignment Operator (=)
x = 10
print(x)       # 10

# 2. Addition Assignment (+=)
x = 10
x += 5
print(x)       # 15

# 3. Subtraction Assignment (-=)
x = 10
x -= 5
print(x)       # 5

# 4. Multiplication Assignment (*=)
x = 10
x *= 5
print(x)       # 50

# 5. Division Assignment (/=)
x = 10
x /= 5
print(x)       # 2.0

# 6. Floor Division Assignment (//=)
x = 10
x //= 3
print(x)       # 3

# 7. Modulus Assignment (%=)
x = 10
x %= 3
print(x)       # 1

# 8. Exponentiation Assignment (**=)
x = 10
x **= 2
print(x)       # 100

# input
name = input("enter your name")
print("welcom",name)

# type casting
age = int(input("Enter Your age:"))
age+=5
print("Your age is",age)

# conver number to string

sales = 50000
text = "Total sales:" + str(sales)
print(text,type(text))

# Salary calculation

name_of_Employee  = input("Enter Name:")
salary = int(input("Enter Salary:"))
Bonus = float(input("Enter Bonus Amount:"))
Tax = float(input("Enter Tax Amount:"))

Gross_Salary = salary + Bonus
tax_Amount = (Gross_Salary*Tax)/100
Net_Salary = Gross_Salary-tax_Amount

print("----------------------------")
print("name_of_Employee Is:",name_of_Employee)
print("Mr",name_of_Employee,"your Bonus is: ",Bonus)
print("And Mr",name_of_Employee,"your Tax is: ",Tax)
print("And Finaly Mr",name_of_Employee,"your Net Salary is: ",Net_Salary)
print("Thank For Contacting With Us",name_of_Employee)

# string indexing
name = "Munawar"
print(name)
print(name[4])
print(name[-4])

# string slicing
name = "Munawar"
print(name)
print(name[1:4])
print(name[-4:-1])

Status = "DataAnalyst"
print(Status[0:4])
print(Status[:4])
print(Status[4:11])
print(Status[-7:-1])
print(Status[-6:])

# skip the word
Status = "DataAnalyst"
print(Status[0:12:3])
print(Status[0:12:4])

# Reverse
Status = "DataAnalyst"
print(Status[::-1])