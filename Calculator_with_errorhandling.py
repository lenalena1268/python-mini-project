def calculator():
    while True:
        try:
            a = int(input("Enter your first number :"))
            b =int(input("Enter your second number:"))
            op = input("Enter the operation you want to perform(+-,*,/) :")

            if op == "+":
                print("Result:",a+b)
            elif op == "-":
                print("Result:",a-b)
            elif op =="*":
                print("Result:",a*b)
            elif op == "/":
                print("Result:",a/b)
            else:
                raise ValueError("Invalid Opeartor!")
        except ValueError as e:
            print("Error:",e)
        except ZeroDivisionError:
            print("Error:Division by zero is not allowed!")
        finally:
            print("Thank you for using this calculator")

calculator()
                  

    