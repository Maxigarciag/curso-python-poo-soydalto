from abc import ABC, abstractmethod

class Automovil(ABC):
    @abstractmethod
    def arrancar(self):
        pass

    @abstractmethod
    def apagar(self):
        pass


class Sedan(Automovil):
    def arrancar(self):
        print("El sedán ha arrancado.")

    def apagar(self):
        print("El sedán se ha apagado.")


auto1 = Sedan()
auto1.arrancar()