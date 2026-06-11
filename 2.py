# ==========================
# Q2 Abstract Class Vehicle
# ==========================
# Q2. Create Abstract class Vehicle with: (4 Marks)
# • Abstract methods: start(), stop(), fuel_type()
# Create 3 child classes:
# • Car fi 'Car started' / 'Petrol'
# • Bike fi 'Bike started' / 'Petrol'
# • Tesla fi 'Tesla started' / 'Electric'
# Create objects and call all methods
from abc import ABC,abstractmethod
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Petrol")


class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def fuel_type(self):
        print("Petrol")


class Tesla(Vehicle):
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Tesla stopped")

    def fuel_type(self):
        print("Electric")


print("\n===== Q2 Vehicle =====")
vehicles = [Car(), Bike(), Tesla()]

for v in vehicles:
    v.start()
    v.stop()
    v.fuel_type()
