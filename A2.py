class vehicle:
    def __init__(self,Max_Speed,Mileage):
        self.Max_Speed = Max_Speed
        self.Mileage = Mileage
    
    def display(self):
        print(f"The Max Speed of this car is {self.Max_Speed} and the Milage of this car is {self.Mileage}")

car = vehicle(100,18)
car.display()