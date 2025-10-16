class Dog:
    def sound(self):
        return "Woof!"
class cat:
    def sound(self):
        return "Meow!"
for animal in [Dog(),cat()]:
    print(animal.sound())
