class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def info(self):
        print(f"Nome do animal: [{self.nome}] / Idade: [{self.idade}] anos")

class Cachorro(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def latir(self):
        print(f"Nome do animal: [{self.nome}] / Idade: [{self.idade}] anos / Raça: [{self.raca}] / Latindo agora: Au Au")

animal1 = Cachorro('Rex', 14, 'Rotvaller')
animal1.info()
animal1.latir()