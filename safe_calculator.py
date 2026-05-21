def safe_calculator():
    print('Welcome to the safe calculator!')

    while True:
        try:
            num1 = int(input('Please enter the first number'))
        except ValueError:
            print('Please enter a proper numerical value.')
            continue

        try:
            num2 = int(input('Please enter the second number.'))
        except ValueError:
            print('Please enter a proper numerical value.')
            continue

        op = input('Please choose between + , - , * , or / : ')

        # Perform the calculation
        try:
            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                result = num1 / num2
            


            

            