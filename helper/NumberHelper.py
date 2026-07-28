from helper import EnumsHelper
from helper.EnumsHelper import QUINIELA, SORTEO2, CIFRAS
from helper.model.NumbersDTO import NumberDto
from persistance import ConnectionManager, CommonRepository

jugada = []

def add(number, fecha,quiniela: QUINIELA,sorteo: SORTEO2,pos):
    jugada.append(NumberDto(number,fecha,quiniela,sorteo,pos).to_sql())

def persist():
    ConnectionManager.execute_batch(jugada)
    jugada.clear()
    ConnectionManager.connection.commit()

def add_to_repro(fecha,quiniela,sorteo):
    ConnectionManager.execute(F"INSERT INTO REPROCESO(FECHA,QUINIELA,SORTEO)VALUES('{fecha}','{EnumsHelper.quiniela_value2str(quiniela.value)}','{EnumsHelper.sorteo_value2str(sorteo.value)}');")

def repro_list():
    return CommonRepository.get_repros()

def delete_repro_entry(index):
    ConnectionManager.execute(f"DELETE FROM REPROCESO WHERE ID = {index};")