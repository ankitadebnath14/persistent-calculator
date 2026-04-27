HISTORY_FILE = "history.txt"

def show_history():
    file = open(HISTORY_FILE, "r")
    line = file.readlines()

    if len(line) == 0:
        print("No History Found")

    for line in reversed(line):
        print (line.strip())
               
    file.close()

def clear_file():
    file = open(HISTORY_FILE, "w")
    file.close()

def save_data(equation , result):
    file = open(HISTORY_FILE, "a")
    file.write(equation + "=" + str(result) + "\n")
    file.close()

def calculation(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print(" this is invalid, Please enter a valid details, (e.g = 9+8)like that ")
        return
    
    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2

    elif op == "-":
        result = num1 - num2

    elif op == "*":
        result = num1 * num2

    elif op == "/":
        if num2 == 0:
            print("element is not divided by zero")
            return
        result = num1 / num2

    elif op =="**":
        result = num1 ** num2

    elif op == "//":
        result = num1 // num2

    else:
        print("This is an invalid operator,Please enter a valid operator")

    if int(result)==result:
        result = int(result)
    print( "RESULT:", result)
    save_data(user_input, result)

def main():
    print("---simple calculator( the history and exit with clear option)")
    while True:
        user_input = input("Enter calculation ( +,-,*,/,**,//) or any command( history, clear, exit):")
        if user_input == "exit":
            print("Good Bye")
            break

        elif user_input =="history":
            show_history()

        elif user_input == "clear":
            clear_file()

        else:
            calculation(user_input)


main()
