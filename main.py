from seres_vivos.ser_vivo import SerVivo
from mamiferos.mamifero import Mamifero
from personas.persona import Persona

def main_poo():
    # Crear ser vivo
    ruperto = SerVivo("Perro", "Pitbull", 5, "Casa")
    ruperto.show_info()
    print('\n')

    # Crear mamifero
    lola = Mamifero("Elefante", "Guerrero Psiquico Ancestral", 3, "Africa", "Sin pelaje")
    lola.show_info()
    print('\n')

    # Crear persona
    jose = Persona("Jose", "Humano", 30, "Haiti", "Oscuro", "Ingeniero Civil")
    jose.show_info()
    print('\n')

if __name__ == "__main__":
    main_poo()