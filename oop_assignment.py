# Smartphone base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")


# Inheritance: GamingSmartphone (child class)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # call parent constructor
        self.gpu = gpu

    # Polymorphism: override info()
    def info(self):
        print(f"Gaming Smartphone -> Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, GPU: {self.gpu}")


# Create objects
phone1 = Smartphone("Samsung", "S24", 256)
phone2 = GamingSmartphone("Asus", "ROG 8", 512, "Adreno 750")

# Call methods
phone1.info()
phone1.call("0712345678")

phone2.info()
phone2.call("0787654321")

# Polymorrphism Challenge (Example with vehicles)
class Vehicle:
    def move(self):
        print("The vehicle is moving...")


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Create objects
v1 = Car()
v2 = Plane()
v3 = Boat()

# Polymorphism: same method name, different outputs
for v in (v1, v2, v3):
    v.move()
