
age = 18 #Integer
temperature = 37.77 #Float
greeting = "Hello"
isMarried = True #Boolean

print("I am",age,"years old")
print("The body temperature of the patient is",temperature,"degrees Celsius")
print(greeting, "Cyril")
print("Are you Married ? :", isMarried)


# Data Structures - Multiple values stored in a single variable
cars = ["Toyota", "Audi", "Mercedes", "BMW"] #list - Ordered and changable
fruits = ("apple", "banana", "cherry") #Tuple - Ordered and unchangable
countries = {"Italy", "Germany", "France", "Spain"} #Set - Unordered
student = {
    "firstname" : "John Smith",
    "age" : 19,
    "course" : "Fullstack",
    "gender" : "Male",
}

print(cars)
print(fruits)
print(countries)
print(student)
print(student.get("firstname"))

# Typecasting - Converting from one datatype to another
print(int(temperature))
