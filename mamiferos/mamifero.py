from seres_vivos.ser_vivo import SerVivo

class Mamifero(SerVivo):
    def __init__(self, name, specie, age, habitat, fur_color):
        super().__init__(name, specie, age, habitat)
        self.fur_color = fur_color
        self.warm_blooded = True

    # parir en el periodo de gestacion
    def parir(self):
        if self.alive:
            print(f'{self.name} is giving birth.')
        else:
            print(f'{self.name} is not alive and cannot give birth.')

    # eat
    def eat(self, food):
        if self.alive:
            print(f'{self.name} is eating {food}.')
        else:
            print(f'{self.name} is not alive and cannot eat.')

    def show_info(self):
        super().show_info()
        print(f'Fur Color: {self.fur_color}')

