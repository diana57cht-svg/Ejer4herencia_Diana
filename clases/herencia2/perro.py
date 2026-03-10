from clases.herencia1.animal import Animal

class Perro (Animal):
    def __init__(self, especie, nombre,fuerzamordida):
        super().__init__(especie, nombre)
        self.fuerzamordida = fuerzamordida
    
    def __str__(self):
        return super().__str__()+" "+ self.fuerzamordida
    
    def ladrar(self):
        print("El perro está ladrando")