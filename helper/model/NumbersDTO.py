from datetime import datetime
from helper.EnumsHelper import QUINIELA, SORTEO2


class NumberDto:
    def __init__(self, number, fecha=datetime.now(),quiniela = "",sorteo="",pos=0):
        self.fecha = fecha
        self.quiniela = quiniela
        self.sorteo = sorteo
        self.pos = pos
        try:
            if len(str(number)) > 3:
                self.number4c = int(str(number)[:4])
            else:
                self.number4c = int(str(number))
        except ValueError:
            print(f"dato incorrecto. Numero: {number},Pos: {pos}, Fecha: {fecha}, Quiniela: {quiniela.name}, Sorteo: {sorteo.name}")
            print("Se asume cero")
            self.number4c = 0

        self.number_str_4c: str = f"{self.number4c:04}"
        self.number3c = int(self.number_str_4c[1:])
        self.number_str_3c: str = f"{self.number3c:03}"
        self.number2c: int = int(self.number_str_3c[1:])
        self.number_str_2c: str = f"{self.number2c:02}"
        self.number1c: int = int(self.number_str_2c[1:])
        self.number_str_1c: str = f"{self.number1c:01}"
        self.unidad_mil = int(self.number_str_4c[0])
        self.centena = int(self.number_str_4c[1])
        self.decena = int(self.number_str_4c[2])

    def to_sql(self) -> str:
        return (f"INSERT INTO JUGADAS (fecha, quiniela, sorteo, pos,number4c,number_str_4c,number3c,number_str_3c,number2c,number_str_2c,number1c,number_str_1c,unidad_mil,centena,decena )"
                f"VALUES('{self.fecha}','{self.quiniela}','{self.sorteo}',{self.pos},{self.number4c},'{self.number_str_4c}',{self.number3c},'{self.number_str_3c}',{self.number2c},'{self.number_str_2c}',{self.number1c},'{self.number_str_1c}'"
                f",{self.unidad_mil},{self.centena},{self.decena});")


