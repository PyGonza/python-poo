from mamiferos.mamifero import Mamifero
from seres_vivos.ser_vivo import SerVivo

class Persona(Mamifero):
    def __init__(self, name, specie, age, habitat, skin_color, occupation):
        super().__init__(name, specie, age, habitat, skin_color)
        self.skin_color = skin_color
        self.occupation = occupation
        self.think = True

    # hablar
    def hablar(self, message):
        if self.alive:
            print(f'{self.name} is speaking: {message}')
        else:
            print(f'{self.name} is not alive and cannot speak.')

    # trabajar
    def trabajar(self):
        if self.alive:
            print(f'{self.name} is working as a {self.occupation}.')
        else:
            print(f'{self.name} is not alive and cannot work.')

    def show_info(self):
        SerVivo.show_info(self)
        print(f'Skin Color: {self.skin_color}')
        print(f'Occupation: {self.occupation}')