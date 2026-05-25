def movie_ticket_cal():
    print('Welcome to the movie ticket calculator!')

    while True:
        try:
            num1 = int(input('Please enter the total cost of the movie. '))
        except ValueError:
            print('Please enter a proper numerical value. ')
            continue

        try:
            num2 = int(input('Please enter how many people there are. '))
        except ValueError:
            print('Please enter a proper numerical value. ')

            continue
        try:
            answer = num1 / num2
            print(f'The amount per person is {answer} .')
        except ZeroDivisionError:
            print('Cannot divide by zero.')
            continue
        break

movie_ticket_cal()       

    
