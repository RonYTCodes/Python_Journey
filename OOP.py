class Car:
    def __init__(self, make, model, year, forSale):
        self.make = make
        self.model = model
        self.year = year
        self.forSale = forSale

    def start_engine(self):
        return f"The {self.year} {self.make} {self.model}'s engine has started."

    def stop_engine(self):
        return f"The {self.year} {self.make} {self.model}'s engine has stopped."

    def honk(self):
        return "Beep beep!"

volvo = Car("Volvo", "XC90", 2021, True)

print(volvo.start_engine())