# def nasiruddind(Abbas_ke_ki_bolbe):
#     print(f"{Abbas_ke_ki_bolbe} Mirza Abbas")

# abbas = input("enter anything you wanna say to abbas bro:")
# print = nasiruddind(abbas)



#calculator
def add(P,Q):
    return P + Q

def substract (P,Q):
    return P-Q

def multiply(P,Q):
    return P * Q
def divide(P,Q):
    return P/Q

def calculator(num_1, num_2):
    print("please select the operation.")
    print("Add(+)")
    print("subtarct(-)")
    print("multiply(*)")
    print("divide(?)")

    choice = input("please enter choice (+,-,*,/): ")
    if choice =='+':
        print(f"{num_1} + {num_2} = {add(num_1,num_2)}")
    elif choice == '-':
        print(f"{num_1}-{num_2} = {substract(num_1,num_2)}")
    elif choice == '*':
        print(f"{num_1}*{num_2} = {multiply(num_1,num_2)}")
    elif choice == '/':
        print(f"{num_1}/{num_2} = {divide(num_1,num_2)}")    
    else:
        print("this is invalid")

num1 = int(input("please enter the first number"))
num2 = int(input("please enter the second number"))    
calculator(num1,num2)