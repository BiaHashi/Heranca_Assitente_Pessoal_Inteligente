class CarregadorUSB:
    def __init__(self, potencia_usb):
        self.potencia_usb = potencia_usb

    def carregar_via_usb(self):
        print(f"Carregando via usb com {self.potencia_usb}")

class Carregador_Sem_Fio:
    def __init__(self, potencia_wireless):
        self.potencia_wireless = potencia_wireless

    def carregar_sem_fio(self):
        print(f"Carregando sem fio com {self.potencia_wireless}")

class Carregador_Hibrido(CarregadorUSB, Carregador_Sem_Fio):
    def __init__(self, potencia_usb, potencia_wireless):
        CarregadorUSB.__init__(self, potencia_usb)
        Carregador_Sem_Fio.__init__(self, potencia_wireless)

    def status(self):
        print(f"Carregador híbrido pronto para qualquer dispositivo!")

carregador1 = Carregador_Hibrido(35, 25)
carregador1.carregar_via_usb()
carregador1.carregar_sem_fio()