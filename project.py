import sys
import time
import pyttsx3
import csv


class PiXiu:
    JOBS = [
        {"job_name": "Delivery Worker", "wage": 2, "IQ_needed": 0},
        {"job_name": "Accountant", "wage": 6, "IQ_needed": 5},
        {"job_name": "Lawyer", "wage": 10, "IQ_needed": 10},
        {"job_name": "Politician", "wage": 15, "IQ_needed": 18},
    ]

    FOODS = [
        {"food_name": "Hot Dog", "price": 3, "bonus": 2},
        {"food_name": "Hamburger", "price": 6, "bonus": 5},
        {"food_name": "Cheese Cake", "price": 12, "bonus": 10},
    ]

    def __init__(self, name: str, IQ=0, money=0):

        self.name = name
        self.IQ = IQ
        self.money = money

    def working(self, job_name: str):
        for job in PiXiu.JOBS:
            if job_name == job["job_name"]:
                if not can_do(self.IQ, job["IQ_needed"]):
                    print(f"{self.name}'s IQ is too low for this job.")
                    say("Boo-hoo")
                    return

                print("Working", end="")
                for _ in range(3):
                    time.sleep(1)
                    print(".", end="", flush=True)

                print("\nWork done!")
                self.money += job["wage"]
                return

        print("Invalid job selection.")

    def eating(self, food_name: str):
        for food in PiXiu.FOODS:
            if food_name == food["food_name"]:
                if not can_afford(self.money, food["price"]):
                    print(f"{self.name} doesn't have enough money.")
                    say("Boo-hoo")
                    return

                self.money -= food["price"]
                self.IQ += food["bonus"]

                print(f"{self.name} enjoyed the meal!")
                say("Yummy")
                return
        print("Invalid food selection.")

def main():
    say("Hi!")
    print("1. New Game")
    print("2. Load Game")
    choice = input("Choose: ")
    if choice == "2":
        pixiu = load_game()
    else:
        name = input("Enter your PiXiu's name: ").strip()
        pixiu = PiXiu(name)

    while True:
        print("\n=== Menu ===")
        print("1. Eating")
        print("2. Playing")
        print("3. Working")
        print("4. Check Status")
        print("5. Save")
        print("6. Exit")

        choice = input("Choose: ").strip()

        match choice:
            case "1":
                food = choose_food(pixiu)
                pixiu.eating(food)

            case "2":
                print("Playing...")
                pixiu.IQ += 1
                say("I think I am smarter!")

            case "3":
                job = choose_job(pixiu)
                pixiu.working(job)

            case "4":
                print(f"{pixiu.name} has {pixiu.money} coins.")
                print(f"{pixiu.name}'s IQ is {pixiu.IQ}.")

            case "5":
                save_game(pixiu)
                print("Game saved.")

            case "6":
                say("Goodbye")
                sys.exit("Goodbye~")

            case _:
                print("Invalid choice.")

def say(context: str):
    try:
        engine = pyttsx3.init()
    except Exception:
        engine = None
    if engine:
        engine.say(context)
        engine.runAndWait()

def choose_job(pixiu):
    print("\nAvailable Jobs:")
    for job in PiXiu.JOBS:
        if pixiu.IQ >= job["IQ_needed"]:
            print(f"- {job['job_name']} (Wage: {job['wage']}, IQ needed: {job['IQ_needed']})")

    return input("Choose a job: ").strip()

def can_do(IQ: int, IQ_needed: int):
    return IQ >= IQ_needed

def choose_food(pixiu):
    print("\n== Welcome ==")
    for food in PiXiu.FOODS:
        print(
            f"- {food['food_name']} (Cost: {food['price']}, IQ +{food['bonus']})"
        )

    return input("Choose food: ").strip()

def can_afford(money: int, price: int):
    return money >= price

def save_game(pixiu: PiXiu, filename="save.csv"):
    data = {
        "name": pixiu.name,
        "IQ": pixiu.IQ,
        "money": pixiu.money,
    }
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=["name", "IQ", "money"])
        writer.writerow(data)

def load_game(filename="save.csv"):
    with open(filename, "r") as file:
        reader = csv.DictReader(file, fieldnames=["name", "IQ", "money"])
        for i in reader:
            name = i["name"]
            IQ = int(i["IQ"])
            money = int(i["money"])
        return PiXiu(name, IQ, money)

if __name__ == "__main__":
    main()
