class Calculator:
    
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y == 0:
            return "Error! Cannot divide by zero."
        return x / y

    def menu(self):
        print("Select Operation : ")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

    def get_valid_number(self, prompt):

        while True:
            user_input = input(prompt)
            try:
                value = float(user_input)
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    def run(self):
        print("Welcome to the Python Calculator Project!")
        
        while True:
            self.menu()
            
            choice = input("Enter your choice (1/2/3/4/5): ")

            if choice == '5':
                print("Exiting calculator")
                break

            if choice in ('1', '2', '3', '4'):
                num1 = self.get_valid_number("Enter first number: ")
                num2 = self.get_valid_number("Enter second number: ")

                result = None
                operator = ""

                if choice == '1':
                    result = self.add(num1, num2)
                    operator_symbol = "+"
                elif choice == '2':
                    result = self.subtract(num1, num2)
                    operator_symbol = "-"
                elif choice == '3':
                    result = self.multiply(num1, num2)
                    operator_symbol = "*"
                elif choice == '4':
                    result = self.divide(num1, num2)
                    operator_symbol = "/"

                if result == "Error! Cannot divide by zero.":
                    print(result)
                else:
                    print(f"{num1} {operator_symbol} {num2} = {result}")
            
            else:
                print("Invalid choice. Please select 1, 2, 3, 4, or 5.")


calc = Calculator()

calc.run()