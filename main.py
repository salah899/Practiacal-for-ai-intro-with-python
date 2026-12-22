import printor as po
cnt =0
while True:
#----------------------------------------------
    if cnt == 3:
        print("Too many wrong attempts")
        break
    cnt=cnt+1
#----------------------------------------------
    po.print_first_list()
    choice1 = po.check_choice()
    match choice1:
        case 1:
            po.check_choice1()
        case 2:
            po.check_choice2()
        case 3:
            po.check_choice3()
        case 4:
            po.check_choice4()
        case 5:
            po.check_choice5()
        case 6:
            po.check_choice6()
        case 7:
            po.check_choice7()
        case 8:
            po.check_choice8()
        case 9:
            po.check_choice9()
        case 10:
            po.check_choice10()
        case 11:
            po.check_choice11()
        case 12:
            po.check_choice12()
        case 13:
            po.check_choice13()
        case 14:
            po.check_choice14()
        case 15:
            po.check_choice15()
        case 16:
            po.check_choice16()
        case 17:
            print("Thank you for using the calculator!")
            break