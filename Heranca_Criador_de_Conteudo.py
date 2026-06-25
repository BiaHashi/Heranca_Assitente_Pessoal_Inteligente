class Fotografia:
    def __init__(self, modelo_camera):
        self.modelo_camera = modelo_camera

    def tirar_foto(self):
        print(f"Câmera {self.modelo_camera} foi usada para gravar este vídeo")

class EditorVideo:
    def __init__(self, software_de_edicao):
        self.software_de_edicao = software_de_edicao
    
    def editar_video(self):
        print(f"{self.software_de_edicao} foi usado para editar este vídeo")

class CriadorDeConteudo(Fotografia, EditorVideo):
    def __init__(self, canal, modelo_camera, software_de_edicao):
        Fotografia.__init__(self, modelo_camera)
        EditorVideo.__init__(self, software_de_edicao)
        self.canal = canal
    
    def publicar(self):
        print(f"Novo vídeo publicado no canal {self.canal}")

channel1 = CriadorDeConteudo("Nostalgia", "Oni980", "Capcut")
channel1.tirar_foto()
channel1.editar_video()
channel1.publicar()