class AssistenteVoz:
    def __init__(self, nome):
        self.nome = nome

    def responder(self, comando):
        print(f"{self.nome} responde ao comando: {comando}")

class AgenteVirtual:
    def __init__(self):
        self.compromissos = []

    def adicionar_evento(self, evento):
        self.compromissos.append(evento)
        print(f"Evento {evento} adicionado à lista de compromissos.")

class AssistenteCompleto (AssistenteVoz, AgenteVirtual):
    def __init__(self, nome):
        AssistenteVoz.__init__(self, nome)
        AgenteVirtual.__init__(self)

    def mostrar_agenda(self):
        print(f"Agenda de {self.nome}: {','.join(self.compromissos)}")

a1 = AssistenteVoz('Charlie')
a1.responder('Falar')
a2 = AgenteVirtual()
a2.adicionar_evento('Aula de programação')
a3 = AssistenteCompleto('Brown')
a3.adicionar_evento("Luta")
a3.responder("Cantar")
a3.mostrar_agenda()
