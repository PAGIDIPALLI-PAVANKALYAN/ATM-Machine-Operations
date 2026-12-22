# ATM MACHINE OPERATIONS

balance = 0
pin = None
customer_name = None


# ACCOUNT CREATION

def account_creation():
    global balance, pin, customer_name

    print('\n--- ACCOUNT CREATION ---')

    customer_name = input('Enter Customer Name: ')

    while True:
        new_pin = input('Create 4 Digit PIN: ')

        if len(new_pin) == 4 and new_pin.isdigit():
            pin = new_pin
            break
        else:
            print('Please enter a valid 4 digit PIN')

    while True:
        opening_balance = float(input('Enter Opening Deposit Amount Rs. '))

        if opening_balance > 0:
            balance = opening_balance
            break
        else:
            print('Opening deposit must be greater than zero')

    print('\nAccount Created Successfully!')
    print('Welcome', customer_name)

    atm()


# PIN VERIFICATION

def check_pin():

    entered_pin = input('Enter your 4 Digit PIN: ')

    if entered_pin == pin:
        print('\nLogin Successful!')
        return True

    else:
        print('Wrong PIN. Please try again.')
        return False


# DEPOSIT

def deposit():
    global balance

    amount = float(input('Enter Deposit Amount Rs. '))

    if amount > 0:
        balance += amount
        print('Amount Deposited Successfully!')
        print('Available Balance Rs.', balance)

    else:
        print('Invalid Deposit Amount')


# WITHDRAW

def withdraw():
    global balance

    amount = float(input('Enter Withdrawal Amount Rs. '))

    if amount <= 0:
        print('Invalid Withdrawal Amount')

    elif amount <= balance:
        balance -= amount

        print('\nWithdrawal Successful!')
        print('Withdrawn Amount Rs.', amount)
        print('Available Balance Rs.', balance)

    else:
        print('Insufficient Balance')


# BALANCE CHECK

def check_bal():

    print('\nYour Available Balance Rs.', balance)


# ATM OPERATIONS

def atm():

    if check_pin():

        while True:

            print('\n------ ATM MENU ------')
            print('1. Balance Check')
            print('2. Deposit')
            print('3. Withdraw')
            print('4. Exit')

            choice = input('Choose Your Option: ')

            if choice == '1':
                check_bal()

            elif choice == '2':
                deposit()

            elif choice == '3':
                withdraw()

            elif choice == '4':
                print('\nThank You For Banking!')
                print('Visit Again.')
                break

            else:
                print('Invalid Choice! Please Select Correct Option.')


# MAIN MENU

while True:

    print('\n====== WELCOME TO ATM ======')
    print('1. Existing User')
    print('2. Account Creation')
    print('3. Exit')

    ch = input('Select Your Option: ')

    if ch == '1':

        if pin is None:
            print('\nNo Account Found! Please Create an Account First.')

        else:
            print('\n--- EXISTING USER LOGIN ---')
            atm()

    elif ch == '2':

        if pin is not None:
            print('\nAccount Already Exists!')

        else:
            account_creation()

    elif ch == '3':
        print('\nThank You For Visiting Our ATM!')
        break

    else:
        print('Invalid Option! Please Choose Again.')
