from funciones import funciones

class pricipal():

    f = funciones()

    def __init__(self):
        pass

    def ejecutarPrograma(self):
        self.f.menuInicial()

p = pricipal()
p.ejecutarPrograma()