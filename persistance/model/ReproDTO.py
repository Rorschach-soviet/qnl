
class ReproDTO:
    def __init__(self,rs):
        self.id =  rs[0]
        self.fecha = rs[1]
        self.quiniela = rs[2]
        self.sorteo = rs[3]