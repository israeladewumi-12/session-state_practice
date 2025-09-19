# class Dog:
#     def bark(self):
#         print("Woof!")

# class Cat:
#     def meow(self):
#         print("Meow!")
# dog1 = Dog()
# dog1.bark()
# cat1 = Cat()   
# cat1.meow()
# dog2 = Dog()
# dog2.bark()
# cat2 = Cat()
# cat2.meow()

# class car:
#     def __init__(self, color, model, year):
#         self.color = color
#         self.model = model
#         self.year = year

#     def properties(self):  
#         print(f"The car is {self.color}, model {self.model}, year {self.year}")
# class owner:
#     def __init__(self, name, age,car):
#         self.name = name
#         self.age = age
#         self.car = car

#     def details(self):
#         print(f"The owner's name is {self.name} and age is {self.age}")
#         # print(f"The owner's car is {self.car.color}, model {self.car.model}, year {self.car.year}")
#         print('Car details:')
#         self.car.properties()
# car1 = car("red", "Toyota", 2020)
# # car1.properties()
# car2 = car("blue", "Honda", 2021)
# # car2.properties() 

# owner1 = owner("Alice", 30, car1)
# # owner1.details()
# owner2 = owner("Bob", 25, car2)
# # owner2.details()
  
# owner1.details()
# print()
# owner2.details()

# class person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def greet(self):
#             print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# person1 = person("Alice", 30)
# person1.greet()


# class user:
#     def __init__(self, username, email,  password):
#         self.username = username
#         self.email = email
#         self.password = password
#     def display_info(self, user):
#         print(f' sending message to {user.username}: Hi {user.username}, its {self.username} here, your email is {user.email} and your password is {user.password}')

# user1 = user("Alice", "alice@gmail.com", "123")
# user2 = user("Bob", " bob@gmail.com", "456")

# user1.display_info(user2)


# class user:
#     def __init__(self, username, email,  password):
#         self.username = username
#         self._email = email
#         self.password = password

#     @property
#     def email(self):
#         print("email accessed")
#         return self._email
#     @email.setter
#     def email(self, new_email):
#         if '@' not in new_email:
#             raise ValueError("Invalid email address")
#         else:
#             print("email updated")
#             self._email = new_email
    
# user1 = user("Alice", "alice@gmail.com", "123")
# new_email = 'ade@mail.com'
# user1.email = new_email  # This will trigger the email setter method
# print(user1.email)  # This will trigger the email property method


# class User:
#     user_count = 0

#     def __init__(self, username, email, password):
#         self.username = username
#         self._email = email
#         self.password = password
#         User.user_count += 1

#     def display_info(self):
#         print(f"Username: {self.username}, Email: {self._email}")

# User1 = User('Alice', 'alicea@gmail.com', '456')
# User2 = User('Bob', 'bob@g,ail.com', '123')
# print(f"Total users created: {User.user_count}")
# User1.display_info()
# User2.display_info()
# print(User1.user_count)

# class BankAccount:

#     MIN_BALANCE = 100

#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"{self.owner} Deposited {amount}. New balance is {self.balance}.")
#         else:
#             print("Deposit amount must be positive.")
        
#     def is_valid_amount(self, amount):
#         return amount > 0
    
#     def _log_transaction(self, transaction_type, amount):
#         print(f"LOGGING.....{transaction_type} of {amount} for {self.owner}. Current balance: {self.balance}")

#     @staticmethod
#     def is_valid_rate(rate):
#         return 0 <= rate <= 5
    
# account = BankAccount("Alice", 500)
# account.deposit(200)

# account.is_valid_amount(100)

# print(BankAccount.is_valid_rate(2))  
# print(BankAccount.is_valid_rate(9)) 



# Escapulation

# class  BadBankAccount:
#     def __init__(self, balance):
#         self.balance = balance
# account = BadBankAccount(0.0)
# account.balance = -1
# print(account.balance) 
# class GoodBankAccount:
#     def __init__(self):
#         self._balance = 0.0

#     @property
#     def balance(self):
#         return self._balance
        
#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit amount must be positive.")
#         self._balance += amount

#     def withdraw(self, amount):
#         if amount <= 0:
#             raise ValueError("Withdrawal amount must be positive.")
#         if amount >= self._balance:
#             raise ValueError("Insufficient funds.")
#         self._balance -= amount

# account = GoodBankAccount()
# print(account._balance)
# account.deposit(1.99)
# print(account._balance)
# account.withdraw(1)
# print(account._balance)
# account.withdraw(1)


# class Emailservice:
#     def _connect(self):
#         print("Connecting to email server...")

#     def _authenticate(self):
#         print("Authenticating user...")

#     def send_email(self):
#         self._connect()
#         self._authenticate()
#         print("Sending email...")

#     def disconnect(self):
#         print("Disconnecting from email server...")

# email = Emailservice()
# email.send_email()




class vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def start(self):
        print(f"The {self.brand} {self.model} is starting.")

    def stop(self):
        print(f"The {self.brand} {self.model} is stopping.")  

class car(vehicle):
    def __init__(self, brand, model, year,  number_of_wheels, number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_wheels = number_of_wheels
        self.number_of_doors = number_of_doors
    
    def bike(vehicle):
        def __init__(self, brand, model, year, number_of_wheels):
            super().__init__(brand, model, year)
            self.number_of_wheels = number_of_wheels
    
    car = car("Toyota", "Camry", 2020, 4, 4)
    bike = bike("Yamaha", "YZF-R3", 2021, 2)
    print(car.__dict__)
    print(bike.__dict__)

    




    # def __init__(self, owner, balance=0):
    #     self.owner = owner
    #     self.balance = balance

    # def deposit(self, amount):
    #     if amount > 0:
    #         self.balance += amount
    #         print(f"{self.owner} Deposited {amount}. New balance is {self.balance}.")
    #     else:
    #         print("Deposit amount must be positive.")
        
    # def withdraw(self, amount):
    #     if amount > 0 and amount <= self.balance:
    #         self.balance -= amount
    #         print(f"{self.owner} Withdrawn {amount}. New balance is {self.balance}.")
    #     else:
    #         print("Invalid withdrawal amount.")