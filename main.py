from clases.gato import Gato
from clases.perro import Perro
from clases.vaca import Vaca

# Polimorfismo: capacidad de los objetos de diferentes clases de responder al mismo método de forma distinta
def hacer_sonido_de_animal(animal):
    print(animal.hacer_sonido())

perro = Perro("firulais")
gato = Gato("pelusa")
vaca = Vaca("lechera")

hacer_sonido_de_animal(perro)
hacer_sonido_de_animal(gato)
hacer_sonido_de_animal(vaca)