HISTORY_FILE = "history.txt"

#function to show history
def show_history():
    file = open(HISTORY_FILE,"r")
    lines = file.readlines()
    if len(lines) == 0:
        print("No history found")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()

#function to clear history 
def clear_history():
    file = open(HISTORY_FILE,"w")
    file.close()
    print("History cleared")


#function to save history 
def save_history(equation,result):
    file = open(HISTORY_FILE,"a")
    file.write(equation + " = " + str(result) + "\n")
    file.close()

def calculate(user_input):
    parts = user_input.split()
    if (len(parts) != 3):
        print("We only support (num1 operator num2) format for evaluation")
        return 

    num1 =float(parts[0])
    operator = parts[1]
    num2 = float(parts[2])
    result = None

    if operator == "+":
        result = num1+num2
    elif operator == "-":
        result = num1-num2
    elif operator =="*":
        result = num1*num2
    elif operator =="/":
        if num2 == 0:
            print("Division by zero!")
        else:
            result = num1/num2
    elif operator =="%":
        result = num1%num2
    else:
        print("Operator not supported")
        return
    print("RESULT:",result)
    save_history(user_input,result)

def main():
    print("---------Calculator----------")
    while True:
        print("enter command history,clear history or exit.")
        user_input = input("Enter the expression with '+,-,*,/,%' only:")
        if user_input.lower() == 'exit':
            return 
        elif user_input.lower() == 'history':
            show_history()
        elif user_input.lower() == 'clear':
            clear_history()
        else:
            calculate(user_input)

main()




    


    
