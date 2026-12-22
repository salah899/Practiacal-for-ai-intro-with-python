# ====================================
def int_input(s=""):
    n = 3
    while n > 0:
        try:
            return int(input(s))
        except ValueError:
            n -= 1
            if n > 0:
                print(f"you entered a character, please enter an integer number. "
                      f"You have {n} tries left.")
    print("Too many invalid attempts, exiting...")
    raise SystemExit("too many wrong attemps")
# ====================================
def float_input(s=""):
    n = 3
    while n > 0:
        try:
            return float(input(s))
        except ValueError:
            n -= 1
            if n > 0:
                print(f"you entered a character, please enter a decimal number. "
                      f"You have {n} tries left.")
    print("Too many invalid attempts, exiting...")
    raise SystemExit("too many wrong attemps")