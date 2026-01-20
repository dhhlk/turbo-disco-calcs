#All Mathematical Functions
from math import *
from PythonProjects.truegames.calc5.use_calculator import rcosh
def fact(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def get_circumference():
    radius = float(input('Enter the radius of the circle: '))
    circumference = 2 * pi * radius
    print(f'The circumference of the circle is: {circumference}')

def get_area_of_rectangle_and_square():
    i = input("Enter 'r' for Rectangle and 's' for Square: ")
    if i == 's':
        s = float(input("Square's Side: "))
        area_of_square = s*s
        print(f"The Area of the given Square is : {area_of_square}")
    elif i == 'r':
        l = float(input("Rectangle's Length: "))
        b = float(input("Rectangle's Breadth: "))
        area_of_rect = l*b
        print(f"The Area of the given Rectangle is : {area_of_rect}")

def get_peri_of_rectangle_and_square():
    i = input("Enter 'r' for Rectangle and 's' for Square: ")
    if i == 's':
        s = float(input("Square's Side: "))
        peri_of_square = 4*s
        print(f"The Perimeter of the given Square is : {peri_of_square}")
    elif i == 'r':
        l = float(input("Rectangle's Length: "))
        b = float(input("Rectangle's Breadth: "))
        peri_of_rect = 2*(l+b)
        print(f"The Perimeter of the given Rectangle is : {peri_of_rect}")

def get_area_of_circle():
    radius = float(input('Enter the radius of the circle: '))
    area = pi * radius * radius
    print(f'The area of the circle is: {area}')

def get_area_of_path():
    length = float(input('Enter the length of the path: '))
    breadth = float(input('Enter the breadth of the path: '))
    area = length * breadth
    print(f'The area of the path is: {area}')

def get_area_of_triangle():
    base = float(input('Enter the base of the triangle: '))
    height = float(input('Enter the height of the triangle: '))
    area = 0.5 * base * height
    print(f'The area of the triangle is: {area}')

def get_pythagorean_theorem():
    a = float(input('Enter the length of side a: '))
    b = float(input('Enter the length of side b: '))
    c = sqrt(a**2 + b**2)
    print(f'The length of side c is: {c}')

def percent():
    a = float(input('Enter the number: '))
    b = float(input('Enter the total number: '))
    percent = a/b*100
    print(f'The percentage is: {percent}%')

def hyperbolic_cosine():
    rcosh()

hyperbolic_cosine()