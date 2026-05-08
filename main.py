#13-misol
class Vehicle:
    def __init__(self, speed):
        self._speed = speed


class Car(Vehicle):
    def __init__(self, speed, fuel):
        super().__init__(speed)
        self._fuel = fuel

    def drive(self):
        print(f"Speed:{self._speed}")

    def refuel(self, x):
        self._fuel += x
        print(f"Fuel:{self._fuel}")


car = Car(120, 50)
car.drive()
car.refuel(10)
