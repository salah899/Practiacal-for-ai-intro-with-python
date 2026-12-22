import math as m
import InputHandeler as IH
#==================================================
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
#=================================================
def square_root(a):
    try:
        if a < 0:
            raise ValueError("Cannot compute square root of a negative number.")
        return m.sqrt(a)
    except ValueError as e:
        raise e
#================================================
def power(a, b):
    return m.pow(a, b)
#================================================
def select_operation(choice, a, b):
    if choice == 1:
        return add(a, b)
    elif choice == 2:
        return subtract(a, b)
    elif choice == 3:
        return multiply(a, b)
    elif choice == 4:
        return divide(a, b)
    else:
        raise ValueError("Invalid operation choice.")
#===============================================
def factorial(n):
    if n < 0 or n != int(n):
        raise ValueError("Input must be a non-negative integer.")

    n = int(n)
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result
#===============================================
def Fibonacci(n):
    if n <= 0:
        raise ValueError("Input must be a positive integer.")

    a = 0
    b = 1

    for i in range(n - 1):
        a, b = b, a + b

    return a

#===============================================
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(m.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
#===============================================
def logarithm(a, base):
    try:
        if a <= 0 or base <= 0 or base == 1:
            raise ValueError("Logarithm is undefined for these values.")
        return m.log(a, base)
    except ValueError as e:
        raise e
#===============================================
def absolute_value(a):
    return abs(a)
#===============================================
def get_gcd(a, b):
    try:
        if a < 0 or b < 0:
            raise ValueError("Input must be non-negative integers.")

        while b:
            a, b = b, a % b

        return abs(a)

    except ValueError as e:
        print(e)
        return None


# ===============================================


def get_lcm(a, b):
    try:
        if a < 0 or b < 0:
            raise ValueError("Input must be non-negative integers.")

        if a == 0 or b == 0:
            return 0

        return abs(a * b) // get_gcd(a, b)

    except ValueError as e:
        print(e)
        return None

#================================================

def e(a):
    return m.exp(a)

#===============================================

def sin(a):
    return m.sin(a)


def cos(a):
    return m.cos(a)


def tan(a):
    if m.cos(a) == 0:
        raise ValueError("Tangent is undefined.")
    return m.tan(a)


def cot(a):
    if m.sin(a) == 0:
        raise ValueError("Cotangent is undefined.")
    return 1 / m.tan(a)


def sec(a):
    if m.cos(a) == 0:
        raise ValueError("Secant is undefined.")
    return 1 / m.cos(a)


def csc(a):
    if m.sin(a) == 0:
        raise ValueError("Cosecant is undefined.")
    return 1 / m.sin(a)


def radians_to_degrees(radians):
    return m.degrees(radians)

#=========================================================================


def logic_and(a, b):
    return bool(a) and bool(b)


def logic_or(a, b):
    return bool(a) or bool(b)


def logic_not(a):
    return not bool(a)


def logic_xor(a, b):
    return bool(a) != bool(b)


def logic_nand(a, b):
    return not (bool(a) and bool(b))


def logic_nor(a, b):
    return not (bool(a) or bool(b))


def logic_xnor(a, b):
    return bool(a) == bool(b)