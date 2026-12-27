class Atm:
    #constructor
    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.menu()

    def menu(self):
        user_input = input("""
        HELLO! HOW CAN I HELP YOU?
        1. Press 1 to generate pin
        2. Press 2 to change pin
        3. Press 3 to check balance
        4. Press 4 to withdraw
        5. Anything else to exit
        """)

        if  user_input == '1':
            #generate pin
            self.create_pin()
            self.menu()

        elif user_input == '2':
            # change pin
            self.change_pin()
            self.menu()
        elif user_input == '3':
            # check balance
            self.check_balance()
            self.menu()
        elif user_input == '4':
            # withdraw
            self.withdraw()
            self.menu()
        else:
            exit()

    def create_pin(self):
        user_pin = input("Generate your pin: ")
        self.pin = user_pin

        user_balance = int(input("Enter your Balance: "))
        self.balance = user_balance

        print("Pin Generated successfully!!!")

    def change_pin(self):
        old_pin = input("Enter Your Old PIN!!!")

        if (old_pin == self.pin):

           new_pin = input("Enter New PIN!!!")
           self.pin = new_pin
           print("Pin Changed Successfully!!!")

        else:
           print("PIN Mismatched!!!")

    def check_balance(self):
        user_pin = input("Enter Your pin: ")

        if (user_pin == self.pin):
            print(f"Your Balance is: {self.balance}")
        else:
            print("Enter the correct PIN!!!")

    def withdraw(self):
        user_pin = input('Enter your PIN: ')

        if (user_pin == self.pin):
            user_amount = int(input('Enter amount to withdraw:'))
            if user_amount <= self.balance:
                self.balance = self.balance - user_amount
                print("Withdrawal successful, Your remaining Balance is: ", self.balance)
            else:
                print("Insufficient Balance!!!")
        else:
            print("Enter correct PIN!!!")
           
           



    

obj = Atm()
