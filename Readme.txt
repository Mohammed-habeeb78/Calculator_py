🧮 Command-Line Calculator with History

A simple yet powerful Python-based command-line calculator that supports basic arithmetic operations — addition, subtraction, multiplication, division, and modulus — with history tracking and clearing functionality.

🚀 Features


✅ Perform arithmetic operations: +, -, *, /, %

✅ Maintain a complete calculation history in history.txt

✅ View past calculations with the history command

✅ Clear all previous calculations with the clear command

✅ Simple, lightweight, and beginner-friendly design

🖥️ How It Works

The calculator operates in a loop, allowing continuous calculations until the user types exit.

Commands:

Command	Description

<num1> <operator> <num2>	Performs the calculation (e.g., 5 + 2)

history	Displays the previous calculations

clear	Deletes all stored history

exit	Exits the calculator

🧩 Example Usage

---------Calculator----------


enter command history,clear history or exit.

Enter the expression with '+,-,*,/,%' only: 5 + 3

RESULT: 8.0


enter command history,clear history or exit.

Enter the expression with '+,-,*,/,%' only: 10 / 2

RESULT: 5.0


enter command history,clear history or exit.

Enter the expression with '+,-,*,/,%' only: history

10 / 2 = 5.0

5 + 3 = 8.0


enter command history,clear history or exit.

Enter the expression with '+,-,*,/,%' only: clear

History cleared

⚙️ How to Run

Clone or download this repository.

Ensure you have Python 3.x installed.

Open a terminal in the project folder.

Run the calculator:

python calculator.py

🧠 Code Highlights

File handling for persistent history using history.txt

Input parsing and validation for safe user input

Modular design with dedicated functions:

calculate() → handles arithmetic

save_history() → saves results

show_history() → displays history

clear_history() → resets history


📂 Project Structure

📦 Calculator-with-History

 ┣ 📜 calculator.py

 ┗ 📜 history.txt

💡 Future Enhancements

🔹 Add support for power (^) and square root operations

🔹 Implement color-coded terminal output

🔹 Create a GUI version using Tkinter or PyQt

🔹 Add error logging

🏁 Author

👤 Mohammed Habeeb Ur Rehman