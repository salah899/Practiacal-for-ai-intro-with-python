import MyMath as mm
import math as m
import random as rd
import Imaginary as im
import equations as eq
import InputHandeler as IH
def print_first_list():
    print("Please enter a number for process:")
    print("1. Basic Arithmetic Operations")
    print("2. Square Root")
    print("3. Factorial")
    print("4. Imaginary & Complex Number Operations")
    print("5. GCD and LCM")
    print("6. Prime Number Check")
    print("7. Fibonacci Sequence")
    print("8. Power Function")
    print("9. Logarithm")
    print("10. Trigonometric Functions")
    print("11. Exponential Function")
    print("12. Absolute Value")
    print("13. Rounding Functions")
    print("14. Logic Operations")
    print("15. Random Number Generation")
    print("16. Equations")
    print("17. Exit")

#==========================================

def check_choice():
    while True:
        try:
            choice1 = IH.int_input("Enter your choice: ")
            if choice1 < 1 or choice1 > 17:
                raise ValueError("Invalid choice. Please enter a number between 1 and 16.")
            break

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    return choice1

#=========================================

def check_choice1():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")
            if choice2 < 1 or choice2 > 4:
                raise ValueError("Please enter a number between 1 and 4.")

            a = IH.float_input("Enter the first number: ")
            b = IH.float_input("Enter the second number: ")

            result = mm.select_operation(choice2, a, b)
            print(f"Result: {result}")
            break

        except (ValueError, ZeroDivisionError) as e:
            print(e)
    
#==========================================

def check_choice2():
    while True:
        try:
            a = IH.float_input("Enter a number: ")
            result = mm.square_root(a)

            print(f"Square root of {a} is {result}")
            break

        except ValueError as e:
            print(e)

#==========================================

def check_choice3():
    while True:
        try:
            n = IH.int_input("Enter a non-negative integer: ")
            if n < 0:
                raise ValueError("Input must be a non-negative integer.")
            break
        except ValueError as e:
            print(e)
    result = mm.factorial(n)
    print(f"Factorial of {n} is {result}")

#==========================================

def check_choice4():
    im.imaginary_operations()
   
#=========================================


def check_choice5():

    print("Choose one of these:")
    print("1. GCD",
          "2. LCM",
          "3. Both",
          sep='\n')

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")

            if choice2 < 1 or choice2 > 3:
                raise ValueError("Invalid choice. Please enter a number between 1 and 3.")

            break

        except ValueError as e:
            print(e)

    # ===============================================

    while True:
        try:
            a = IH.int_input("Enter the first positive integer: ")
            b = IH.int_input("Enter the second positive integer: ")

            if a <= 0 or b <= 0:
                raise ValueError("Both numbers must be positive integers.")

            break

        except ValueError as e:
            print(e)

    # ===============================================

    if choice2 == 1:
        result = mm.get_gcd(a, b)
        print(f"GCD of {a} and {b} is {result}")

    elif choice2 == 2:
        result = mm.get_lcm(a, b)
        print(f"LCM of {a} and {b} is {result}")

    elif choice2 == 3:
        gcd_result = mm.get_gcd(a, b)
        lcm_result = mm.get_lcm(a, b)

        print(f"GCD of {a} and {b} is {gcd_result}")
        print(f"LCM of {a} and {b} is {lcm_result}")

    
#=========================================
def check_choice6():
    while True:
        try:
            n = IH.int_input("Enter a positive integer: ")
            if n <= 0:
                raise ValueError("Input must be a positive integer.")
            break
        except ValueError as e:
            print(e)
    if mm.is_prime(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")

#=========================================
def check_choice7():
    while True:
        try:
            n = IH.int_input("Enter a positive integer: ")
            result = mm.Fibonacci(n)
            print(f"The {n}th Fibonacci number is {result}")
            break
        except ValueError as e:
            print(e)
            
    
#=========================================
def check_choice8():
    while True:
        try:
            a = IH.float_input("Enter the base number: ")
            b = IH.float_input("Enter the exponent: ")
            result = mm.power(a, b)
            print(f"{a} raised to the power of {b} is {result}")
            break
        except ValueError as e:
            print(e)
#=========================================
def check_choice9():
    while True:
        try:
            a = IH.float_input("Enter the number: ")
            base = IH.float_input("Enter the base for logarithm: ")
            result = mm.logarithm(a, base)
            print(f"log base {base} of {a} is {result}")
            break
        except ValueError as e:
            print(e)
#=========================================
def check_choice10():
    print("Choose one of these:")
    print("1. Sine",
          "2. Cosine",
          "3. Tangent",
          "4. Cotangent",
          "5. Secant",
          "6. Cosecant",
          sep='\n')

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")

            if choice2 < 1 or choice2 > 6:
                raise ValueError("Please enter a number between 1 and 6.")

            break

        except ValueError as e:
            print(e)

    # ==========================================

    while True:
        try:
            angle = IH.float_input("Enter the angle in degrees: ")

            if choice2 == 3 or choice2 == 5:
                if angle % 180 == 90:
                    raise ValueError("This function is undefined for this angle.")

            if choice2 == 4 or choice2 == 6:
                if angle % 180 == 0:
                    raise ValueError("This function is undefined for this angle.")

            radians = m.radians(angle)

            if choice2 == 1:
                result = mm.sin(radians)

            elif choice2 == 2:
                result = mm.cos(radians)

            elif choice2 == 3:
                result = mm.tan(radians)

            elif choice2 == 4:
                result = mm.cot(radians)

            elif choice2 == 5:
                result = mm.sec(radians)

            elif choice2 == 6:
                result = mm.csc(radians)

            print(f"Result: {result}")
            break

        except (ValueError, ZeroDivisionError) as e:
            print(e)
#==========================================
def check_choice11():
    while True:
        try:
            a = IH.float_input("Enter a number: ")
            result = mm.e(a)

            print(f"Exponential of {a} is {result}")
            break

        except (ValueError, OverflowError) as e:
            print("Invalid input:", e)

#==========================================
def check_choice12():
    while True:
        try:
            a = IH.float_input("Enter a number: ")
            result = mm.absolute_value(a)
            break
        except ValueError as e:
            print(e)
    print(f"Absolute value of {a} is {result}")
#=========================================
def check_choice13():
    print("Choose one of these:")
    print("1. Round")
    print("2. Round Decimal")
    print("3. Ceil")
    print("4. Floor")
    print("5. Trunc")

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")

            if choice2 < 1 or choice2 > 5:
                raise ValueError("Please enter a number between 1 and 5.")

            break

        except ValueError as e:
            print(e)

    # ==========================================

    while True:
        try:
            a = IH.float_input("Enter a number: ")

            if choice2 == 1:
                result = round(a)

            elif choice2 == 2:
                n = IH.int_input("Enter number of decimal places: ")
                result = round(a, n)

            elif choice2 == 3:
                result = m.ceil(a)

            elif choice2 == 4:
                result = m.floor(a)

            elif choice2 == 5:
                result = m.trunc(a)

            print(f"Result: {result}")
            break

        except (ValueError, OverflowError) as e:
            print(e)
#==========================================
def check_choice14():
    print("Choose one of these:")
    print("1. AND")
    print("2. OR")
    print("3. NOT")
    print("4. XOR")
    print("5. NAND")
    print("6. NOR")
    print("7. XNOR")

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")

            if choice2 < 1 or choice2 > 7:
                raise ValueError("Invalid choice. Please enter a number between 1 and 7.")

            break

        except ValueError as e:
            print(e)

    while True:
        try:
            a = IH.int_input("Enter a (0 or 1): ")

            if a != 0 and a != 1:
                raise ValueError("Please enter 0 or 1.")

            break

        except ValueError as e:
            print(e)

    if choice2 == 3:
        print(f"NOT {a} = {mm.logic_not(a)}")
        return

    while True:
        try:
            b = IH.int_input("Enter b (0 or 1): ")

            if b != 0 and b != 1:
                raise ValueError("Please enter 0 or 1.")

            break

        except ValueError as e:
            print(e)

    operations = {
        1: ("AND", mm.logic_and),
        2: ("OR", mm.logic_or),
        4: ("XOR", mm.logic_xor),
        5: ("NAND", mm.logic_nand),
        6: ("NOR", mm.logic_nor),
        7: ("XNOR", mm.logic_xnor),
    }

    name, func = operations[choice2]

    print(f"{a} {name} {b} = {func(a, b)}")
#==========================================
def check_choice15():
    print("Choose one of these:")
    print("1. Generate a random integer",
          "2. Generate a random float",
          "3. Generate a random number from a list",
          sep='\n')

    while True:
        try:
            choice2 = IH.int_input("Enter your choice: ")

            if choice2 < 1 or choice2 > 3:
                raise ValueError("Please enter a number between 1 and 3.")

            break

        except ValueError as e:
            print(e)

    # ==========================================

    if choice2 == 1:

        while True:
            try:
                lower = IH.int_input("Enter the lower bound: ")
                upper = IH.int_input("Enter the upper bound: ")

                if lower > upper:
                    raise ValueError("Lower must be less than or equal to upper.")

                result = rd.randint(lower, upper)
                print(f"Random integer: {result}")
                break

            except ValueError as e:
                print(e)

    # ==========================================

    elif choice2 == 2:

        while True:
            try:
                lower = IH.float_input("Enter the lower bound: ")
                upper = IH.float_input("Enter the upper bound: ")

                if lower >= upper:
                    raise ValueError("Lower must be less than upper.")

                result = rd.uniform(lower, upper)
                print(f"Random float: {result}")
                break

            except ValueError as e:
                print(e)

# ==========================================

    elif choice2 == 3:

        while True:
            try:
                lst_input = input("Enter numbers separated by commas: ")

                lst = [float(x.strip()) for x in lst_input.split(',')]

                if len(lst) == 0:
                    raise ValueError("List cannot be empty.")

                result = rd.choice(lst)
                print(f"Random number: {result}")
                break

            except ValueError as e:
                print(e)
#===========================================
def check_choice16():
    n=eq.print_list()
    if n==1:
        eq.option1()
    elif n==2:
        eq.option2()
    