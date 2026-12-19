#interactiive menu
def pause(): #go back to the while loop
    input("\nPress Enter to continue...")


def get_number(prompt):
    while True:
        try: #technically looping until something fails
            return float(input(prompt))
        except ValueError: #happens if try is wrong
            print("Invalid input. Please enter a number.")


#print toh
def print_statements_menu():
    while True:
        print("\n~~~ PRINT STATEMENTS ~~~") #makikita kng pinindot yung print
        print("1. What is the print() command?")
        print("2. How to use the command!")
        print("3. Simple print examples")
        print("0. Return to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1": #lalabas if 1 yung pinili
             print("\n--- WHAT IS PRINT ---")
             print(" It is a built-in function that displays text, numbers, or other data onto your screen.") #print explanation
            

        elif choice == "2": #how to use
             print("\n--- HOW TO USE ---")
             print("Simply put \"print()\" into the code.\n The word that you want to show is in the \"()\".\n" 
                   " It must have a \"""\" inside the parathesis before your word in order to work. ")

        elif choice == "3": #print examples
            print("--- PRINT EXAMPLES ---")
            print("An example would be as follows:")
            print("\"print(\"Hello World!\")\"")
            print("This will print or show up as \" Hello World!\" on the tab.")

            print("\nOutput: Hello World!")
            

        elif choice == "0": #end when in the choosing
            break

        else:
            print("Invalid choice.")

        pause()


#Varibales
def variables_menu():
    while True:
        print("\n~~~ VARIABLES ~~~")
        print("1. What are Variables?")
        print("2. Declaring and Assigning Variables")
        print("3. Different Types of Variables")
        print("4. Using Variables in Calculations")
        print("5. Changing Variable Values")
        print("6. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE VARIABLES? ---")
            print("Variables are containers used to store data.\n" \
            "They allow us to save information and use it as we please.")

            print("\nExample:")
            name = "Orion"
            print("name = \"Orion\"")
            print("print(name)")
            print("Output:", name)

        elif choice == "2":
            print("\n--- DECLARING AND ASSIGNING ---")
            print("To create a variable, give it a name and \n " \
            "assign a value using the equal sign (=).")

            print("\nExample:")
            print("age = 19")
            print("name = 'Polaris'")

            age = 19
            name = "Polaris"

            print("\nOutput:")
            print("Name:", name)
            print("Age:", age)

        elif choice == "3":
            print("\n--- TYPES OF VARIABLES ---")

            print("\n1. String (str)")
            name = "Python"
            print("name = 'Python'")
            print("Output:", name)
            print("String stores text.")

            print("\n2. Integer (int)")
            age = 18
            print("age = 18")
            print("Output:", age)
            print("Integer stores whole numbers.")

            print("\n3. Float (float)")
            price = 99.50
            print("price = 99.50")
            print("Output:", price)
            print("Float stores decimal numbers.")

            print("\n4. Boolean (bool)")
            is_student = True
            print("is_student = True")
            print("Output:", is_student)
            print("Boolean stores True or False.")

        elif choice == "4":
            print("\n--- VARIABLES IN CALCULATIONS ---")
            print("Variables can be used in mathematical operations.")

            print("\nExample:")
            print("num1 = 10")
            print("num2 = 5")
            print("total = num1 + num2")

            num1 = 10
            num2 = 5
            total = num1 + num2

            print("\nOutput:")
            print("First Number:", num1)
            print("Second Number:", num2)
            print("Total:", total)

        elif choice == "5":
            print("\n--- CHANGING VARIABLE VALUES ---")

            score = 50
            print("Original code:")
            print("score = 50")
            print("Current score:", score)

            score = 100
            print("\nUpdated code:")
            print("score = 100")
            print("New score:", score)

        elif choice == "6":
            print("\n--- TRY IT YOURSELF ---")
            print("Create your own variables!")

            name = input("Enter your name: ")
            age = int(get_number("Enter your age: "))
            hobby = input("Enter your hobby: ")

            print("\n--- YOUR VARIABLES ---")
            print("name =", name)
            print("age =", age)
            print("hobby =", hobby)

            print("\nCongratulations Passenger!")
            print("You have successfully created your own variables.")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()




def operators_menu():
    while True:
        print("\n~~~ OPERATORS ~~~")
        print("1. What are Operators?")
        print("2. Arithmetic Operators")
        print("3. Assignment Operators")
        print("4. Relational Operators")
        print("5. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE OPERATORS? ---")
            print("Operators are symbols used to perform")
            print("operations on values and variables.")

            print("\nExamples:")
            print("+  Addition")
            print("-  Subtraction")
            print("*  Multiplication")
            print("/  Division")
            print("== Equal to")
            print(">  Greater than")
            print("<  Less than")
            print(">= Greater than or equal to")
            print("<= Less than or equal to")

            print("\n There are 3 types of Operators:")
            print("1. Arithmetic Operators")
            print("2. Assignment Operators")
            print("3. Relational Operators")

        elif choice == "2":
            print("\n--- ARITHMETIC OPERATORS ---")
            print("Arithmetic operators perform mathematical operations.")

            a = 10
            b = 3

            print("\nExample values:")
            print("a = 10")
            print("b = 3")

            print("\nResults:")
            print("Addition (+):", a + b)
            print("Subtraction (-):", a - b)
            print("Multiplication (*):", a * b)
            print("Division (/):", a / b)
            print("Floor Division (//):", a // b)
            print("Modulus (%):", a % b)
            print("Exponent (**):", a ** b)

            print("\nExplanation:")
            print("+ adds, - subtracts, and * multiplies.")
            print("/ divides two numbers.")
            print("// gives the whole-number quotient.")
            print("\"%\" gives the remainder.")
            print("** raises a number to a power.")

        elif choice == "3":
            print("\n--- ASSIGNMENT OPERATORS ---")
            print("Assignment operators give or update values")
            print("stored inside variables.")
        
            number = 10
            print("\nStarting value: number =", number)
        
            number += 5
            print("number += 5 gives:", number)
        
            number -= 3
            print("number -= 3 gives:", number)
        
            number *= 2
            print("number *= 2 gives:", number)
        
            number /= 4
            print("number /= 4 gives:", number)

        elif choice == "4":
            print("\n--- RELATIONAL OPERATORS ---")
            print("These are symbols used in Python to compare " \
            "two values or variables.")
            print("It will answer or result as True or False.")

            print("\nThe 6 Relational operators:")
            print("==  Equal to")
            print("!=  Not equal to")
            print(">   Greater than")
            print("<   Less than")
            print(">=  Greater than or Equal to")
            print("<=  Less than or Equal to")

            a = 10
            b = 5
            print("\nExamples:")
            print("a = 10 while b = 5")
            print(a == b)
            print(a != b)
            print(a > b)
            print(a < b)
            print(a >= b)
            print(a <= b)
            

        elif choice == "5":
            print("\n--- TRY IT YOURSELF ---")
            a = get_number("Enter your first number: ")
            b = get_number("Enter your second number: ")

            print("\n--- YOUR RESULTS ---")
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)

            if b != 0:
                print("Division:", a / b)
                print("Remainder:", a % b)
            else:
                print("Division and remainder are unavailable for zero.")

            print("\nComparison:")
            print("First number is greater:", a > b)
            print("Both numbers are equal:", a == b)

            print("\nYou have successfully used operators!")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()



def conditionals_menu(): #4 conditionals
    while True:
        print("\n~~~ CONDITIONALS ~~~")
        print("1. What are Conditionals?")
        print("2. The If Statement")
        print("3. If-Else Statements")
        print("4. If-Elif-Else Statements")
        print("5. Nested Conditions")
        print("6. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE CONDITIONALS? ---")
            print("Conditionals allow a program to make decisions.")
            print("Python checks whether a certain condition is True or False.")
            print("\nThey help programs choose what action to perform.")
            print("\nExample:")
            print("If it is raining, bring an umbrella.")
            print("Otherwise, you do not need one.")

        elif choice == "2":
            print("\n--- THE IF STATEMENT ---")
            print("An if statement executes code only when")
            print("a certain condition is True.")

            print("\nExample:")
            print("age = 18")
            print("if age >= 18:")
            print("    print('You are an adult.')")

            age = 18

            if age >= 18:
                print("\nOutput:")
                print("You are an adult.")

        elif choice == "3":
            print("\n--- IF-ELSE STATEMENTS ---")
            print("If-else gives the program two possible paths.")
            print("The if block runs when True.")
            print("The else block runs when False.")

            print("\nExample:")
            print("age = 15")
            print("if age >= 18:")
            print("    print('Adult')")
            print("else:")
            print("    print('Minor')")

            age = 15

            print("\nOutput:")
            if age >= 18:
                print("Adult")
            else:
                print("Minor")

            print("\nExplanation:")
            print("Because age is less than 18,")
            print("Python executes the else block.")

        elif choice == "4":
            print("\n--- IF-ELIF-ELSE STATEMENTS ---")
            print("Elif means 'else if'.")
            print("It allows Python to check multiple conditions.")

            print("\nExample:")
            print("grade = 85")
            print("if grade >= 90:")
            print("    print('Excellent')")
            print("elif grade >= 75:")
            print("    print('Passed')")
            print("else:")
            print("    print('Failed')")

            grade = 85

            print("\nOutput:")
            if grade >= 90:
                print("Excellent")
            elif grade >= 75:
                print("Passed")
            else:
                print("Failed")

            print("\nExplanation:")
            print("Python checks each condition in order.")
            print("The first True condition is executed.")

        elif choice == "5":
            print("\n--- NESTED CONDITIONS ---")
            print("A nested condition is an if statement")
            print("inside another if statement.")

            print("\nExample:")
            print("age = 20")
            print("has_id = True")
            print("if age >= 18:")
            print("    if has_id:")
            print("        print('Entry allowed')")

            age = 20
            has_id = True

            print("\nOutput:")
            if age >= 18:
                if has_id:
                    print("Entry allowed")
                else:
                    print("Please present an ID.")
            else:
                print("You are too young.")

            print("\nExplanation:")
            print("The first condition checks the age.")
            print("The second condition checks the ID.")
            print("Both conditions must be satisfied.")

        elif choice == "6":
            print("\n--- TRY IT YOURSELF ---")
            grade = get_number("Enter your grade (0-100): ")

            print("\n--- YOUR RESULT ---")

            if 0 <= grade <= 100:
                if grade >= 90:
                    print("Excellent!")
                elif grade >= 75:
                    print("Congratulations! You passed.")
                else:
                    print("You failed. Keep practicing!")
            else:
                print("Invalid grade. Enter a value from 0 to 100.")

            print("\nYou have successfully used conditionals!")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()

# loop loop
def loops_menu():
    while True:
        print("\n~~~ LOOPS ~~~")
        print("1. What are Loops?")
        print("2. The For Loop")
        print("3. The While Loop")
        print("4. Using Range()")
        print("5. Break and Continue")
        print("6. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE LOOPS? ---")
            print("Loops allow Python to repeat a set of instructions.")
            print("Instead of writing the same code many times,")
            print("we can use loops to repeat it automatically.")

            print("\nThere are two common types:")
            print("1. For Loop")
            print("2. While Loop")

            print("\nExample:")
            print("A loop can display Hello five times.")

        elif choice == "2":
            print("\n--- THE FOR LOOP ---")
            print("A for loop repeats instructions for each" \
            "item in a sequence.")

            print("\nExample:")
            print("for number in range(1, 6):")
            print("    print(number)")

            print("\nOutput:")
            for number in range(1, 6):
                print(number)

            print("\nExplanation:")
            print("The loop starts at 1 and ends at 5.")
            print("It repeats the print statement for each number.")

        elif choice == "3":
            print("\n--- THE WHILE LOOP ---")
            print("A while loop repeats instructions as long" \
            "as its condition remains True.")

            print("\nExample:")
            print("number = 1")
            print("while number <= 5:")
            print("    print(number)")
            print("    number += 1")

            print("\nOutput:")
            number = 1
            while number <= 5:
                print(number)
                number += 1

            print("\nExplanation:")
            print("The loop continues while number is " \
            "less than or equal to 5.")
            print("The number increases after every repetition.")

        elif choice == "4":
            print("\n--- USING RANGE() ---")
            print("The range() function generates a sequence" \
            "of numbers that can be used in a loop.")

            print("\nExample 1:")
            print("range(5)")
            print("Output:")
            for number in range(5):
                print(number, end=" ")

            print("\n\nExample 2:")
            print("range(1, 6)")
            print("Output:")
            for number in range(1, 6):
                print(number, end=" ")

            print("\n\nExample 3:")
            print("range(2, 11, 2)")
            print("Output:")
            for number in range(2, 11, 2):
                print(number, end=" ")

            print("\n\nExplanation:")
            print("range(stop) starts at zero.")
            print("range(start, stop) sets the starting number.")
            print("range(start, stop, step) sets the interval.")
            print("The stop number is not included.")

        elif choice == "5":
            print("\n--- BREAK AND CONTINUE ---")
            print("Break stops a loop immediately.")
            print("Continue skips the current repetition.")

            print("\nExample 1: BREAK")
            print("for number in range(1, 6):")
            print("    if number == 3:")
            print("        break")
            print("    print(number)")

            print("\nOutput:")
            for number in range(1, 6):
                if number == 3:
                    break
                print(number)

            print("\nExample 2: CONTINUE")
            print("for number in range(1, 6):")
            print("    if number == 3:")
            print("        continue")
            print("    print(number)")

            print("\nOutput:")
            for number in range(1, 6):
                if number == 3:
                    continue
                print(number)

            print("\nExplanation:")
            print("Break stops the entire loop.")
            print("Continue skips only the current repetition.")

        elif choice == "6":
            print("\n--- TRY IT YOURSELF ---")
            limit = int(get_number("Enter a number to count up to: "))

            if 1 <= limit <= 100:
                print("\nCounting using a for loop:")
                for number in range(1, limit + 1):
                    print(number)
                print("\nYou have successfully used a loop!")
            else:
                print("Please enter a number from 1 to 100.")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()


#lia list

def lists_menu():
    while True:
        print("\n~~~ LISTS ~~~")
        print("1. What are Lists?")
        print("2. Creating a List")
        print("3. Accessing List Items")
        print("4. Adding and Removing Items")
        print("5. Looping Through a List")
        print("6. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE LISTS? ---")
            print("A list is used to store multiple items " \
            "inside a single variable.")

            print("\nExample:")
            print("fruits = ['Apple', 'Banana', 'Mango']")

        elif choice == "2":
            print("\n--- CREATING A LIST ---")
            print("Lists are created using square brackets [].")

            print("\nExample:")
            print("colors = ['Red', 'Blue', 'Green']")

            colors = ["Red", "Blue", "Green"]

            print("\nOutput:")
            print(colors)

        elif choice == "3":
            print("\n--- ACCESSING LIST ITEMS ---")
            print("Each item in a list has an index. \n" \
            "The program starts counting indexes at zero.")

            fruits = ["Apple", "Banana", "Mango", "Orange"]

            print("\nExample:")
            print("fruits =", fruits)
            print("fruits[0] = Apple")
            print("fruits[1] = Banana")
            print("fruits[2] = Mango")

            print("\nOutput:")
            print("First item:", fruits[0])
            print("Second item:", fruits[1])
            print("Last item:", fruits[-1])

            print("\nExplanation:")
            print("Index 0 refers to the first(Apple) item.")
            print("Index 1 refers to the second(Banana) item.")
            print("Index -1 refers to the last(Mango) item.")

        elif choice == "4":
            print("\n--- ADDING AND REMOVING ITEMS ---")
            print("Python provides methods to modify lists.")

            print("\nCommands include:")
            print("append() adds an item to the end.")
            print("remove() removes a specific item.")
            print("pop() removes an item by index, "
            "or the last item when no index is given.")
            
            fruits = ["Apple", "Banana"]

            print("\nExample:")    
            print("Starting list:", fruits)

            print("\nUsing append():")
            print("fruits.append('Mango')")

            fruits.append("Mango")
            print("Updated list:", fruits)

            print("\nUsing remove():")
            print("fruits.remove('Apple')")

            fruits.remove("Apple")
            print("Updated list:", fruits)

            print("\nUsing pop():")
            print("fruits.pop()")

            fruits.pop()
            print("Updated list:", fruits)

        elif choice == "5":
            print("\n--- LOOPING THROUGH A LIST ---")
            print("A loop can display every item in a list.")

            fruits = ["Apple", "Banana", "Mango"]

            print("\nExample:")
            print("for fruit in fruits:")
            print("    print(fruit)")

            print("\nOutput:")
            for fruit in fruits:
                print(fruit)

        elif choice == "6":
            print("\n--- TRY IT YOURSELF ---")
            items = []

            print("Create your own list by entering 3 items.")

            for i in range(3):
                item = input(f"Enter item {i + 1}: ")
                items.append(item)

            print("\nYour list:", items)

            print("\nNumber of items:", len(items))

            new_item = input("\nEnter another item to add: ")
            items.append(new_item)

            print("Updated list:", items)

            print("\nCongratulations! You have created and modified a of your own list.")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()

#function function
def functions_menu():
    while True:
        print("\n~~~ FUNCTIONS ~~~")
        print("1. What are Functions?")
        print("2. Creating a Function")
        print("3. Calling a Function")
        print("4. Parameters and Arguments")
        print("5. Return Values")
        print("6. Try It Yourself")
        print("0. Return to Main Menu")

        choice = input("\nChoose a lesson: ")

        if choice == "1":
            print("\n--- WHAT ARE FUNCTIONS? ---")
            print("Functions are reusable blocks of code " \
            "that perform a specific task.")

            print("\nInstead of writing the same code repeatedly,")
            print("we can create a function and use it whenever needed.")

            print("\nExample:")
            print("A greeting function can display a welcome message.")


        elif choice == "2":
            print("\n--- CREATING A FUNCTION ---")
            print("Functions are created using the def keyword.")

            print("\nTo give context:")
            print("def > tells Python that we are creating a function.")
            print("greet(the name used in the following example)"
            " > is the name of the function.")
            print("The indented line is the code inside it.")
            
            print("\nExample:")
            print("def greet():")
            print("    print('Hello, World!')")

            def greet():
                print("Hello, World!")

            print("\nOutput after running greet():")
            greet()

        elif choice == "3":
            print("\n--- CALLING A FUNCTION ---")
            print("Creating a function does not automatically " \
            "run its instructions.")
            print("We need to call it using its name and parentheses.")
            print("An example would be greet() then putting greet() again at the end.")

            print("\nExample:")
            print("def welcome():")
            print("    print('Welcome to Python!')")
            print("")
            print("welcome()")

            def welcome():
                print("Welcome to Python!")

            print("\nOutput:")
            welcome()

        elif choice == "4":
            print("\n--- PARAMETERS AND ARGUMENTS ---")
            print("Parameters are variables written inside " \
            "a function's parentheses.")
            print("Arguments are the actual values passed to it.")

            print("\nExample:")
            print("def greet(name):")
            print("    print('Hello', name)")
            print("")
            print("greet('Alex')")

            def greet(name):
                print("Hello", name)

            name = "Alex"

            print("\nOutput:")
            greet(name)

        elif choice == "5":
            print("\n--- RETURN VALUES ---")
            print("The return keyword sends a result " \
            "back from a function.")

            print("\nTo give context:")
            print("Functions can add two number.")
            print("The return command sends the answer back to the certain program.")
            print("The selected variable stores the returned value.")

            print("\nExample:")
            print("def add(a, b):")
            print("    return a + b")
            print("")
            print("result = add(5, 3)")
            print("print(result)")

            def add(a, b):
                return a + b

            result = add(5, 3)

            print("\nOutput:")
            print(result)


        elif choice == "6":
            print("\n--- TRY IT YOURSELF ---")

            def personalized_greeting(name):
                return "Hello, " + name + "! Welcome to Python."

            name = input("Enter your name: ")

            print("\nYour function output:")
            print(personalized_greeting(name))

            print("\nNow let's do the addition function.")

            def addition(a, b):
                return a + b

            first = get_number("Enter first number: ")
            second = get_number("Enter second number: ")

            answer = addition(first, second)

            print("\nYour answer:", answer)

            print("\nCongratulations!")
            print("You have successfully used functions.")

        elif choice == "0":
            break

        else:
            print("Invalid choice. Please select 0-6.")

        pause()

def main(): #main menu, this is what they will see first ngl
    while True:
        print("\n======================================")
        print("       PYTHON FUNDAMENTALS MENU")
        print("======================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("0. Exit")
        print("======================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            print_statements_menu()

        elif choice == "2":
            variables_menu()

        elif choice == "3":
            operators_menu()

        elif choice == "4":
            conditionals_menu()

        elif choice == "5":
            loops_menu()

        elif choice == "6":
            lists_menu()

        elif choice == "7":
            functions_menu()

        elif choice == "0":
            print("\nThank you for using the interactive menu!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 0-8.")

#run
if __name__ == "__main__":
    main()
