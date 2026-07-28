from helper import EnumsHelper
from helper.EnumsHelper import QUINIELA, SORTEO2, CIFRAS
from persistance import ConnectionManager
from persistance.model.ReproDTO import ReproDTO


def get_last_date():
    ConnectionManager.execute("select max(fecha) from jugadas")
    return ConnectionManager.cursor.fetchone()[0]

def check_date(date):
    ConnectionManager.execute(f"select count(fecha) from jugadas where fecha = '{date}'")
    return ConnectionManager.cursor.fetchone()[0]

def get_repros():
    return_list=[]
    ConnectionManager.execute("SELECT * FROM REPROCESO;")
    rp = ConnectionManager.cursor.fetchall()
    for rs in rp:
        return_list.append(ReproDTO(rs))
    return return_list

def get_premio_by_cifra(date_from, date_to, sorteo: SORTEO2, quiniela: QUINIELA, pos,cifras: CIFRAS):
    return_list = []
    sql = f"select {cifras.value} from jugadas where pos = {pos} and quiniela = '{EnumsHelper.quiniela_value2str(quiniela.value)}' and sorteo ='{EnumsHelper.sorteo_value2str(sorteo.value)}' and fecha between '{date_from}' and '{date_to}'"
    ConnectionManager.execute(sql)
    rp = ConnectionManager.cursor.fetchall()
    for rs in rp:
        return_list.append(rs[0])
    return return_list