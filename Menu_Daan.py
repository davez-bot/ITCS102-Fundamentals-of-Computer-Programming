#Interactive Menu Finals Project
import os

def main_menu():
    while True:
        os.system("cls")
        print("=====================================")
        print("INTERACTIVE MENU FINAL PROJECT")
        print("=====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Try Coding!")
        print("9. Exit")
        print("=====================================")

        option = input("Enter your selected option (1-9): ")

        if option == "1":
            print_statements_program()
        elif option == "2":
            variables_program()
        elif option == "3":
            operators_program()
        elif option == "4":
            conditionals_program()
        elif option == "5":
            loops_program()
        elif option == "6":
            lists_program()
        elif option == "7":
            functions_program()
        elif option == "8":
            try_coding_program()
        elif option == "9":
            print("Thank you for using the Interactive Menu Final Project!")
            break
        else:
            input("PLEASE CHOOSE FROM 1-9 ONLY!! Press Enter...")

#Menus

def print_statements_menu():
    print("\n=======PRINT STATEMENTS MENU========")
    print("1. Printing Statements")
    print("2. Printing Multiple Lines")
    print("3. Printing With Variables")
    print("4. Back To Main Menu")
    print()

def variables_menu():
    print("\n=======VARIABLES MENU========")
    print("1. String Variable")
    print("2. Integer Variable")
    print("3. Multiple Variables")
    print("4. Back To Main Menu")
    print()

def operators_menu():
    print("\n=======OPERATORS MENU========")
    print("1. Arithmetic Operators")
    print("2. Comparison Operators")
    print("3. Logical Operators")
    print("4. Back To Main Menu")
    print()

def conditionals_menu():
    print("\n=======CONDITIONALS MENU========")
    print("1. If Statement")
    print("2. If-Else Statement")
    print("3. Elif Statement")
    print("4. Back To Main Menu")
    print()

def loops_menu():
    print("\n=======LOOPS MENU========")
    print("1. For Loop")
    print("2. While Loop")
    print("3. Break Statement")
    print("4. Continue Statement")
    print("5. Back To Main Menu")
    print()

def lists_menu():
    print("\n=======LISTS MENU========")
    print("1. Creating Lists")
    print("2. Accessing List Elements")
    print("3. Modifying Lists")
    print("4. Back To Main Menu")
    print()

def functions_menu():
    print("\n=======FUNCTIONS MENU========")
    print("1. Defining Functions")
    print("2. Calling Functions")
    print("3. Function Parameters")
    print("4. Back To Main Menu")
    print()

#functions for each program/menus

#for print statements program

def print_statements_program():
    while True:
        os.system("cls")
        print_statements_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||Print Statement|||")
            print("------------------------------")
            print("Type print(), then put your \nmessage inside the quotes.")
            print("\nExample:")
            print('\nprint("Hello, World!")')
            print("\nOutput: \nHello, World!")

        elif option == "2":
            print("|||Print Multiple Lines|||")
            print("------------------------------")
            print("Type print(), then put your \nlines inside three quotes.")
            print("\nExample:")
            print('\nprint("""Roses are red,')
            print("The sky is blue,")
            print('I am learning Python""")')
            print("\nOutput: \nRoses are red, \nThe sky is blue, \nI am learning Python")

        elif option == "3":
            print("|||Print with Variables|||")
            print("------------------------------")
            print("A variable is like a box that \nstores a value.")
            print("\nExample:")
            print('\nname = "Davez"')
            print('print("Hello,", name)')
            print("\nOutput: \nHello, Davez")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#for variables program

def variables_program():
    while True:
        os.system("cls")
        variables_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||String Variable|||")
            print("------------------------------")
            print("A string is text. Put it \ninside quotes.")
            print("\nExample:")
            print('\nname = "Davez"')
            print("print(name)")
            print("\nOutput: \nDavez")

        elif option == "2":
            print("|||Integer Variable|||")
            print("------------------------------")
            print("An integer is a whole number. \nNo quotes needed.")
            print("\nExample:")
            print("\nage = 18")
            print("print(age)")
            print("\nOutput: \n18")

        elif option == "3":
            print("|||Multiple Variables|||")
            print("------------------------------")
            print("You can make many variables \nand print them together.")
            print("\nExample:")
            print('\nname = "Davez"')
            print("age = 18")
            print("print(name, age)")
            print("\nOutput: \nDavez 18")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

# for operators program

def operators_program():
    while True:
        os.system("cls")
        operators_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||Arithmetic Operators|||")
            print("------------------------------")
            print("They are used to do math. \n+ = add, - = subtract, \n* = multiply, / = divide")
            print("\nExample:")
            print("\na = 10")
            print("b = 5")
            print("print(a + b)")
            print("print(a - b)")
            print("print(a * b)")
            print("print(a / b)")
            print("\nOutput:\n\n15\n5\n50\n2.0")

        elif option == "2":
            print("|||Comparison Operators|||")
            print("------------------------------")
            print("They compare two values. \nThe answer is True or False.")
            print("== equal, != not equal, \n> greater than, < less than")
            print("\nExample:")
            print("\na = 10")
            print("b = 5")
            print("print(a == b)")
            print("print(a != b)")
            print("print(a > b)")
            print("print(a < b)")
            print("\nOutput:\n\nFalse\nTrue\nTrue\nFalse")

        elif option == "3":
            print("|||Logical Operators|||")
            print("------------------------------")
            print("They combine True and False.")
            print("and = both must be True")
            print("or = at least one is True")
            print("not = gives the opposite")
            print("\nExample:")
            print("\na = True")
            print("b = False")
            print("print(a and b)")
            print("print(a or b)")
            print("print(not a)")
            print("\nOutput:\n\nFalse\nTrue\nFalse")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#for conditionals program

def conditionals_program():
    while True:
        os.system("cls")
        conditionals_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||If Statement|||")
            print("------------------------------")
            print("It runs the code only if \nthe condition is True.")
            print("\nExample:")
            print("\nage = 18")
            print("if age >= 18:")
            print('    print("You are an adult")')
            print("\nOutput:\n\nYou are an adult")

        elif option == "2":
            print("|||If-Else Statement|||")
            print("------------------------------")
            print("If the condition is False, \nthe else part runs.")
            print("\nExample:")
            print("\nage = 15")
            print("if age >= 18:")
            print('    print("You are an adult")')
            print("else:")
            print('    print("You are a minor")')
            print("\nOutput:\n\nYou are a minor")

        elif option == "3":
            print("|||Elif Statement|||")
            print("------------------------------")
            print("Use elif to check \nanother condition.")
            print("\nExample:")
            print("\ngrade = 85")
            print("if grade >= 90:")
            print('    print("Excellent")')
            print("elif grade >= 75:")
            print('    print("Passed")')
            print("else:")
            print('    print("Failed")')
            print("\nOutput:\n\nPassed")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#for loops program

def loops_program():
    while True:
        os.system("cls")
        loops_menu()
        option = input("Enter your selected option (1-5): ")
        os.system("cls")

        if option == "1":
            print("|||For Loop|||")
            print("------------------------------")
            print("It repeats code a set \nnumber of times.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    print(i)")
            print("\nOutput:\n\n1\n2\n3\n4\n5")

        elif option == "2":
            print("|||While Loop|||")
            print("------------------------------")
            print("It repeats code while the \ncondition is True.")
            print("\nExample:")
            print("\ncount = 1")
            print("while count <= 3:")
            print('    print("Hello")')
            print("    count = count + 1")
            print("\nOutput:\n\nHello\nHello\nHello")

        elif option == "3":
            print("|||Break Statement|||")
            print("------------------------------")
            print("break stops the loop.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    if i == 3:")
            print("        break")
            print("    print(i)")
            print("\nOutput:\n\n1\n2")

        elif option == "4":
            print("|||Continue Statement|||")
            print("------------------------------")
            print("continue skips the current \nturn and goes to the next one.")
            print("\nExample:")
            print("\nfor i in range(1, 6):")
            print("    if i == 3:")
            print("        continue")
            print("    print(i)")
            print("\nOutput:\n\n1\n2\n4\n5")

        elif option == "5":
            break

        else:
            print("PLEASE CHOOSE FROM 1-5 ONLY!!")

        input("\nPress Enter to continue...")

#for lists program

def lists_program():
    while True:
        os.system("cls")
        lists_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||Creating Lists|||")
            print("------------------------------")
            print("A list stores many values. \nUse square brackets [ ].")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print("print(fruits)")
            print("\nOutput:\n\n['apple', 'banana', 'mango']")

        elif option == "2":
            print("|||Accessing Lists|||")
            print("------------------------------")
            print("Use the position number. \nCounting starts at 0.")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print("print(fruits[0])")
            print("print(fruits[2])")
            print("\nOutput:\n\napple\nmango")

        elif option == "3":
            print("|||Modifying Lists|||")
            print("------------------------------")
            print("You can change an item, \nadd one, or remove one.")
            print("\nExample:")
            print('\nfruits = ["apple", "banana", "mango"]')
            print('fruits[1] = "grapes"')
            print('fruits.append("orange")')
            print('fruits.remove("apple")')
            print("print(fruits)")
            print("\nOutput:\n\n['grapes', 'mango', 'orange']")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#for functions program

def functions_program():
    while True:
        os.system("cls")
        functions_menu()
        option = input("Enter your selected option (1-4): ")
        os.system("cls")

        if option == "1":
            print("|||Defining Functions|||")
            print("------------------------------")
            print("A function is a block of code \nwith a name. Use def to make one.")
            print("\nExample:")
            print("\ndef greet():")
            print('    print("Hello!")')
            print("\nOutput:\n\n(nothing yet, it is not called)")

        elif option == "2":
            print("|||Calling Functions|||")
            print("------------------------------")
            print("Type the function name with () \nto run it.")
            print("\nExample:")
            print("\ndef greet():")
            print('    print("Hello!")')
            print("\ngreet()")
            print("\nOutput:\n\nHello!")

        elif option == "3":
            print("|||Function Parameters|||")
            print("------------------------------")
            print("A parameter lets you send \na value into a function.")
            print("\nExample:")
            print("\ndef greet(name):")
            print('    print("Hello,", name)')
            print('\ngreet("Davez")')
            print("\nOutput:\n\nHello, Davez")

        elif option == "4":
            break

        else:
            print("PLEASE CHOOSE FROM 1-4 ONLY!!")

        input("\nPress Enter to continue...")

#for try coding program

def try_coding_program():
    memory = {}  # remembers the user's variables between runs

    while True:
        os.system("cls")
        print("|||Try Coding!|||")
        print("------------------------------")
        print("Type your own Python code below.")
        print("Press Enter on an empty line to run it.")
        print("Type back to return to the main menu.")
        print("\nExample: print('Hello!')\n")

        lines = []
        while True:
            line = input(">>> ")
            if line.lower() == "back":
                return
            if line == "":
                break
            lines.append(line)

        code = "\n".join(lines)

        print("\nOutput:\n")
        try:
            exec(code, memory)
        except Exception as error:
            print("Oops! There is a mistake in your code:")
            print(error)

        input("\nPress Enter to try again...")

main_menu()