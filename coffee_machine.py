#coffee Machine project

class MenuItem:
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.cost = cost
        self.ingredients = {
            "water": water,
            "coffee": coffee,
            "milk":milk
        }

class Menu:
    def __init__(self):
        self.menu = [
            MenuItem(name = "latte", water= 50, milk=250, coffee = 25, cost = 5.50),
            MenuItem(name = "espresso", water= 30, milk=350, coffee = 45, cost = 8.35),
            MenuItem(name = "cappauchino", water= 20, milk=200, coffee = 65, cost = 10)
        ]
    
    def get_items(self):
        options= ""       
        for item in self.menu:
            options += f"{item.name}/"
        return options
    
    def find_drink(self, drink):
        for item in self.menu:
            if drink == item.name:
                return item
        print (f"No drink Availabe in this name: {drink}")
        return None

class CoffeeMaker:
    def __init__(self):
        self.resources = {
            "water": 1000,
            "milk": 750,
            "coffee": 500
        }
    
    def report(self):
        print(f"Water: {self.resources['water']}ml")
        print(f"Milk: {self.resources['milk']}ml")
        print(f"Coffee: {self.resources['coffee']}g")
    
    def is_resources_sufficient(self, drink):
        for item in drink.ingredients:
            if drink.ingredients[item] > self.resources[item]:
                print("Sorry, not enough resources to make this drink.")
                return False
        return True
    
    def make_coffee(self, order):
        for item in order.ingredients:
            self.resources[item] -= order.ingredients[item]
        return f"Here is your {order.name} ☕ Enjoy!"

class MoneyMachine:
    currency = "$"
    coin_values = {
        'dime': 0.10,
        'half': 0.50,
        'quarter': 0.25,
        'dollar': 1.00
    }

    def __init__(self):
        self.profit = 0
        self.money_received = 0

    def report(self):
        print(f"Total Profit: ${self.profit}")

    def process_coins(self):
        self.money_received = 0 
        print("Please insert coins:")
        for coin in self.coin_values:
            self.money_received += int(input(f"How many {coin}s?: ")) * self.coin_values[coin]
        return self.money_received
    
    def make_payment(self, cost):
        self.process_coins()
        if self.money_received >= cost:
            change = round(self.money_received - cost, 2)
            if change > 0:
                print(f"Here is your change: {self.currency}{change}")
            self.profit += cost
            return True
        else:
            print("Sorry, not enough money. Money refunded.")
            return False

moneyMachine = MoneyMachine()
menu = Menu()
coffeeMaker = CoffeeMaker()

is_on = True

while is_on:
    options = menu.get_items()
    choice = input(f"What would you like? ({options}): ").lower()
    
    if choice == "off":
        is_on = False
        print("Turning off the machine... Goodbye!")
    
    elif choice == "report":
        coffeeMaker.report()
        moneyMachine.report()
    
    else:
        drink = menu.find_drink(choice)
        if drink:
            if coffeeMaker.is_resources_sufficient(drink) and moneyMachine.make_payment(drink.cost):
                print(coffeeMaker.make_coffee(drink))