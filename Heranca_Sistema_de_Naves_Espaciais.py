class Nave:
    def __init__(self, nome, velocidade):
        self.nome = nome
        self.velocidade = velocidade

    def status(self):
        print(f"Nave [{self.nome}] voa a [{self.velocidade}] km/h")

class Nave_de_Batalha(Nave):
    def __init__(self, nome, velocidade, poder_ataque):
        super().__init__(nome, velocidade)
        self.poder_ataque = poder_ataque

    def atacar(self):
        print(f"Nave [{self.nome}] ataca com poder [{self.poder_ataque}]")

nave_1 = Nave("BlueBird", 180 )
nave_2 = Nave_de_Batalha("WarWeast", 360, "tiro lazer")
nave_1.status()
nave_2.atacar()