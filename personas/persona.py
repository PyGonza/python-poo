from mamiferos.mamifero import Mamifero     

class Persona(Mamifero):
    def __init__(self, name, specie, age, habitat, fur_color, occupation):
        super().__init__(name, specie, age, habitat, fur_color)
        self.occupation = occupation
        self.think = True

    #hablar
    def hablar(self, message):
        if self.alive:
            print(f'{self.name} is speaking: {message}')
        else:
            print(f'{self.name} is not alive and cannot speak.')

    #trabajar
    def trabajar(self):
        if self.alive:
            print(f'{self.name} is working as a {self.occupation}.')
        else:
            print(f'{self.name} is not alive and cannot work.')

    def show_info(self):
        super().show_info()
        print(f'Occupation: {self.occupation}')