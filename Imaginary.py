import InputHandeler as IH
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero.')
    return a / b


# 2. Other complex number operations
def conjugate(a):
    return a.conjugate()


def magnitude(a):
    return abs(a)


def real_part(a):
    return a.real


def imaginary_part(a):
    return a.imag


def get_complex_number():
    while True:
        try:
            a = complex(input('Enter a complex number (example: 3+4j): '))
            return a
        except ValueError:
            print('Invalid number. Please try again.')


def check_choice():
    while True:
        try:
            choice = IH.int_input('Enter your choice: ')
            if choice < 1 or choice > 9:
                raise ValueError('Please enter a number between 1 and 9.')
            return choice
        except ValueError as e:
            print(e)


def print_menu():
    print('\nImaginary and Complex Number Operations:')
    print('1. Addition')
    print('2. Subtraction')
    print('3. Multiplication')
    print('4. Division')
    print('5. Conjugate')
    print('6. Magnitude')
    print('7. Real Part')
    print('8. Imaginary Part')
    print('9. Back to Main Menu')


def imaginary_operations():
    while True:
        print_menu()
        choice = check_choice()

        if choice == 9:
            return

        a = get_complex_number()

        if choice >= 1 and choice <= 4:
            b = get_complex_number()

        try:
            if choice == 1:
                result = add(a, b)
            elif choice == 2:
                result = subtract(a, b)
            elif choice == 3:
                result = multiply(a, b)
            elif choice == 4:
                result = divide(a, b)
            elif choice == 5:
                result = conjugate(a)
            elif choice == 6:
                result = magnitude(a)
            elif choice == 7:
                result = real_part(a)
            elif choice == 8:
                result = imaginary_part(a)

            print('Result:', result)
        except ValueError as e:
            print(e)

