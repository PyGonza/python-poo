class SerVivo:
    def __init__(self, name, specie, age, habitat):
        self.name = name
        self.specie = specie
        self.age = age
        self.habitat = habitat
        self.alive = True

    def eat(self, food):
        if self.alive:
            print(f'{self.name} is eating {food}.')
        else:
            print(f'{self.name} is not alive and cannot eat.')
    
    def sleep(self, sleep):
        if self.alive:
            print(f'{self.name} is {sleep}.')
        else:
            print(f'{self.name} is not alive and cannot sleep.')

#Mostrar info    
    def show_info(self):
        print(f'Name: {self.name}')
        print(f'Specie: {self.specie}')
        print(f'Age: {self.age}')
        print(f'Habitat: {self.habitat}')
