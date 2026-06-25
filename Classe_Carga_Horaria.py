class Curso:
    def __init__(self, nome, carga_horaria):
        self.nome = nome
        self.carga_horaria = carga_horaria

    def detalhes(self):
        print(f"Curso: [{self.nome}] / Carga Horária: [{self.carga_horaria}]h")

class Programacao(Curso):
    def __init__ (self, nome, carga_horaria, linguagem):
        super().__init__(nome, carga_horaria)
        self.linguagem = linguagem

    def tecnologia(self):
        print(f"Este curso está focado em [{self.linguagem}]")

aluno1 = Programacao('Alex', 2.088, 'JavaScript')
aluno2 = Programacao('Giuliana', 3.132, 'C++')
aluno1.tecnologia()
aluno2.detalhes()