from clases.herencia2.gato import Gato
from clases.herencia2.perro import Perro
from clases.herencia2.pez import Pez

def main():
    gat= Gato("persa", "michi", "15 km/h")
    print()
    print("**************************************************")
    print(gat)
    gat.respirar()
    gat.maullar()
    per= Perro("husky", "Ares", "56555")
    print()
    print("****************************************")
    print(per)
    per.respirar()
    per.ladrar()
    pe= Pez("beta", "panchito", "2")
    print(pe)
    print()
    print("**************************************************")
    pe.respirar()
    pe.nadar()
    

if __name__ == "__main__":
    main()