class Animal:
    def __init__(self, num_of_legs, color) -> None:
        self.num_of_legs = num_of_legs
        self.color = color

    def make_sound(self, sound):
        print(f'Это животное {self.color} и оно {sound}')


class Bird(Animal):
    def __init__(self, num_of_legs, color, can_fly=True) -> None:
        self.can_fly = can_fly

        Animal.__init__(self, num_of_legs, color)

    def make_sound(self, sound):
        if self.can_fly == True:
            print(f'Это летающая {self.color} птица и она {sound}')
        else:
            print(f'Это не летающая {self.color} птица и она {sound}')


elephant = Animal(4, 'черное')
elephant.make_sound('трубит')

duck = Bird(2, 'белая', True)
duck.make_sound('крякает')


