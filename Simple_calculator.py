
def calc(num1,op,num2): # parameters are  first num, operator, and second number
    if op=="+":
        try:
            return num1+num2
        except TypeError: # the exceptions are in case the values cannot be operated on
            print(f"cannot add {num1} and {num2}, try again")

    elif op=="-":
        try:
            return num1-num2
        except TypeError:
            print(f"cannot subtract {num1} and {num2}, try again")

    elif op=="*":
        try:
            return num1*num2
        except TypeError:
            print(f"cannot multiply {num1} and {num2}, try again")

    elif op=="/":
        try:
            return num1/num2
        except ZeroDivisionError:
            print('cannot divide by 0, try again')
        except TypeError:
            print(f"cannot divide {num1} and {num2}, try again")

    else:
        print("incorrect operator") # if this is the case a +, -, *, or/ could not be found in split function and op still is ""
        return None



def split_exp(exp): #parameter is input
    op_count=0
    num1=None # starting with values that would not work in calc function in case the split doesn't work as planned
    op=""
    num2=None
    for i in range(0,len(exp)):
        if exp[i]=="+" or  exp[i]=="-" or  exp[i]=="/" or  exp[i]=="*": # check were to split by finding where the operator is
            try:
                num1= float(exp[0:i]) #in case value before operator could not be converted
                op_count+=1

            except ValueError:
                print('Formating error:')


            op = exp[i:i + 1] # operator


            try:
                num2 = float(exp[i + 1:]) #in case value after operator could not be converted

            except ValueError:
                print('Formating error:')
    return num1,op,num2

def display_exp():
    math_prob = input("Enter simple expression (+, -, /, or *): ")
    num1,op,num2=split_exp(math_prob)
    ans=calc(num1,op,num2)
    if ans is None: # ans is none when an operator could not be found or an operation was attempted but there was an error
        display_exp()
    else:
        print(f"{math_prob} = {ans:.2f}")
display_exp()


