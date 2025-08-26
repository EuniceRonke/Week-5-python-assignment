# Assignmenr 1 - Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Child class (inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # Call parent constructor
        self.gpu = gpu

    def play_game(self, game):
        print(f"Playing {game} on {self.brand} {self.model} with {self.gpu} GPU!")

# Create objects
phone1 = Smartphone("Samsung", "S22", 128)
phone2 = GamingPhone("Asus", "ROG 6", 256, "Adreno 730")

# Test methods
phone1.info()
phone1.call("08012345678")

phone2.info()
phone2.play_game("PUBG Mobile")

