import MyMath as mm
import InputHandeler as IH
def print_list():
    print(
        "1. Solving two equations:",
        "                       a1x1+b1x2=c1",
        "                       a2x1+b2x2=c2",
        sep='\n')
    print(
        "2. Solving Quadratic equation:",
        "                       aX^2-bX-c=0",
        sep='\n'
    )
    try:
        n=IH.int_input("Enter your choise")
        if n>2 or n<=0:
            raise ValueError ("please enter a valid number like")
        else:
            return n
    except ValueError as e:
        print (e)
#==========================================
def option1():
    print ("Enter a1:")
    a1=IH.int_input()
    print ("Enter b1:")
    b1=IH.int_input()
    print ("Enter c1:")
    c1=IH.int_input()
    print ("Enter a2:")
    a2=IH.int_input()
    print ("Enter b2:")
    b2=IH.int_input()
    print ("Enter c2:")
    c2=IH.int_input()
    try:
        if (a1*b2 - a2*b1) == 0:
            raise ValueError("this equations can't be solved")
        ans1=((c1*b2 - c2*b1)/(a1*b2 - a2*b1))
        ans2=((a1*c2 - a2*c1)/(a1*b2 - a2*b1))
        print(f"x1 = {ans1}",f"x2 = {ans2}",sep='\n')
    except ValueError as e:
        print (e)
#========================================
def BinarySearchForAnswerOption2(a,b,c):
    l=0
    r=1000000
    mid =l+((l+r)/2)
    for i in range(32):
        if ((a*mm.power(mid,2))+(b*mid))-c < 0:
            l=mid+1
        elif ((a*mm.power(mid,2))+(b*mid))-c > 0:
            r=mid-1
        else:
            return mid
        mid =l+((l+r)/2)
    else:
        return mid
#========================================
def option2():
    print ("Enter a:")
    a=IH.int_input()
    print ("Enter b:")
    b=IH.int_input()
    print ("Enter c:")
    c=IH.int_input()
    print(f"X = {BinarySearchForAnswerOption2(a,b,c)}")