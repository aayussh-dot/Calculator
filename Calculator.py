import math
from colorama import Fore, Style, init

# Initialize colorama for colored output
init(autoreset=True)

class Calculator:
    def __init__(self):
        print(Fore.CYAN + Style.BRIGHT + "🔢 Advanced Python Calculator Initialized!\n")

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    def power(self, a, b):
        return a ** b

    def factorial(self, n):
        return math.factorial(n)

    def sqrt(self, n):
        return math.sqrt(n)

    def log(self, n, base=10):
        return math.log(n, base)

    def trigonometric(self, func, angle):
        radians = math.radians(angle)
        if func == "sin":
            return math.sin(radians)
        elif func == "cos":
            return math.cos(radians)
        elif func == "tan":
            return math.tan(radians)
        else:
            raise ValueError("Invalid trigonometric function.")

    def evaluate_expression(self, expression):
        """Evaluates arithmetic expressions safely."""
        try:
            # Replace ^ with ** for power operation
            expression = expression.replace("^", "**")
            result = eval(expression, {"__builtins__": None}, vars(math))
            return result
        except Exception as e:
            raise ValueError("Invalid expression!") from e


def main():
    calc = Calculator()
    while True:
        print(Fore.BLUE + "\n===== CALCULATOR MENU =====")
        print("1. Basic Operations (+, -, *, /, ^)")
        print("2. Factorial")
        print("3. Square Root")
        print("4. Logarithm")
        print("5. Trigonometric Functions (sin, cos, tan)")
        print("6. Evaluate Expression")
        print("7. Exit")

        choice = input(Fore.CYAN + "Enter your choice: ").strip()

        try:
            if choice == "1":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                op = input("Enter operation (+, -, *, /, ^): ").strip()

                if op == "+":
                    print(Fore.GREEN + f"Result: {calc.add(a, b)}")
                elif op == "-":
                    print(Fore.GREEN + f"Result: {calc.subtract(a, b)}")
                elif op == "*":
                    print(Fore.GREEN + f"Result: {calc.multiply(a, b)}")
                elif op == "/":
                    print(Fore.GREEN + f"Result: {calc.divide(a, b)}")
                elif op == "^":
                    print(Fore.GREEN + f"Result: {calc.power(a, b)}")
                else:
                    print(Fore.RED + "Invalid operator!")

            elif choice == "2":
                n = int(input("Enter number: "))
                print(Fore.GREEN + f"Result: {calc.factorial(n)}")

            elif choice == "3":
                n = float(input("Enter number: "))
                print(Fore.GREEN + f"Result: {calc.sqrt(n)}")

            elif choice == "4":
                n = float(input("Enter number: "))
                base = input("Enter base (default 10): ").strip()
                base = int(base) if base else 10
                print(Fore.GREEN + f"Result: {calc.log(n, base)}")

            elif choice == "5":
                func = input("Enter function (sin/cos/tan): ").strip().lower()
                angle = float(input("Enter angle in degrees: "))
                print(Fore.GREEN + f"Result: {calc.trigonometric(func, angle)}")

            elif choice == "6":
                expr = input("Enter expression (e.g., 2*(3+5)^2): ")
                print(Fore.GREEN + f"Result: {calc.evaluate_expression(expr)}")

            elif choice == "7":
                print(Fore.YELLOW + "👋 Exiting Calculator. Goodbye!")
                break

            else:
                print(Fore.RED + "Invalid choice!")

        except Exception as e:
            print(Fore.RED + f"Error: {e}")


if __name__ == "__main__":
    main()
