class car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
    def start(self):
        print(f"The {self.year} {self.make} {self.model} is starting.")
    def stop(self):
        print(f"The {self.year} {self.make} {self.model} is stopping.\n")
car1=car("Toyota","Camry",2022)
car2=car("Toyota","Camry",2023)
car1.start()
car1.stop()
car2.start()
car2.stop()



    
