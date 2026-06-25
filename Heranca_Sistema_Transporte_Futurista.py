class Drone:
    def __init__(self, altitude_maxima):
        self.altitude_maxima = altitude_maxima

    def voar(self):
        print(f'Drone subindo até {self.altitude_maxima} metros.')

class CarroAutonomo:
    def __init__(self, autonomia_km):
        self.autonomia_km = autonomia_km

    def dirigir(self):
        print(f'Carro dirigindo automaticamente por {self.autonomia_km} km.')

class VeiculoFuturista(Drone, CarroAutonomo):
    def __init__(self, altitude_maxima, autonomia_km, nome):
        Drone.__init__(self, altitude_maxima)
        CarroAutonomo.__init__(self, autonomia_km)
        self.nome = nome

    def transformar(self):
        print(f"{self.nome} ~ alternando entre modo aéreo e terresatre")

carro1 = Drone(5000)
carro2 = CarroAutonomo(250)
carro3 = VeiculoFuturista(7000, 780, 'Xeroline')
carro1.voar()
carro2.dirigir()
carro3.voar()
carro3.dirigir()
carro3.transformar()