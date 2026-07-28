import os
import statistics
from datetime import timedelta, datetime

from helper.EnumsHelper import CIFRAS, QUINIELA, SORTEO2
from persistance import CommonRepository
from stats.model import Stat2cDTO


def stat_2c(date_from,date_to,sorteo: SORTEO2,quiniela: QUINIELA,pos):
    lista= [0] * 100
    premios = CommonRepository.get_premio_by_cifra(date_from,date_to,sorteo,quiniela,pos,CIFRAS.NUMBER_2C)
    posibles = list()

    for p in premios:
        lista[p] = lista[p] + 1

    mediana = statistics.median_low(lista)
    promedio = sum(lista)/len(lista)
    delta = abs(promedio - mediana)
    rango_h = int(mediana+delta)
    rango_l = int(mediana-delta)

    for i in range(100):
        if rango_l <= lista[i] <= rango_h:
            posibles.append(i)
        print(f"{i}\t{lista[i]}")

    print(f"Cantidad de fechas: {len(premios)}")
    print(f"Mediana: {mediana}")
    print(f"Promedio: {promedio}")
    print(f"delta: {delta}")
    print(f"Rango: {rango_l}, {rango_h}")
    print(f"posibles: {",".join(str(num) for num in posibles)} cant: {len(posibles)}")

def stat_1c(date_from,date_to,sorteo: SORTEO2,quiniela: QUINIELA,pos):
    lista = [0] * 10
    premios = CommonRepository.get_premio_by_cifra(date_from, date_to, sorteo, quiniela, pos, CIFRAS.DECENA)

    for p in premios:
        lista[p] = lista[p] + 1
    for i in range(10):
        print(f"{i}\t{lista[i]}")

def stat_2c_v2(date_to,window,sorteo: SORTEO2,quiniela: QUINIELA):
    lista_unidad = [0] * 10
    lista_decena = [0] * 10

    date_from = datetime.strptime(date_to, "%Y-%m-%d") - timedelta(days=window)

    premios_unidad = CommonRepository.get_premio_by_cifra(date_from, date_to, sorteo, quiniela, 1, CIFRAS.NUMBER_1C)
    premios_decena = CommonRepository.get_premio_by_cifra(date_from, date_to, sorteo, quiniela, 1, CIFRAS.DECENA)

    for u in premios_unidad:
        lista_unidad[u] = lista_unidad[u] + 1
    
    tuple_unidad = sorted(list(zip([x for x in range(10)],lista_unidad)),key=lambda x: x[1])
    
    for d in premios_decena:
        lista_decena[d] = lista_decena[d] + 1

    tuple_decena= sorted(list(zip([x for x in range(10)],lista_decena)),key=lambda x: x[1])

    respstat_11  = []
    respstat_21  = []
    respstat_31  = []

    respstat_12  = []
    respstat_22  = []
    respstat_32  = []

    respstat_13  = []
    respstat_23  = []
    respstat_33  = []

    respstat_10_u = []
    respstat_d_9 = []

    for d in range(3):
        for u in range(3):
            respstat_11.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_11.sort()
    for d in range(3,6):
        for u in range(3):
            respstat_21.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_21.sort()
    for d in range(6,9):
        for u in range(3):
            respstat_31.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_31.sort()

    for d in range(3):
        for u in range(3,6):
            respstat_12.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_12.sort()
    for d in range(3,6):
        for u in range(3,6):
            respstat_22.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_22.sort()
    for d in range(6,9):
        for u in range(3,6):
            respstat_32.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_32.sort()

    for d in range(3):
        for u in range(6,9):
            respstat_13.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_13.sort()
    for d in range(3,6):
        for u in range(6,9):
            respstat_23.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_23.sort()
    for d in range(6,9):
        for u in range(6,9):
            respstat_33.append(int(str(tuple_decena[d][0])+str(tuple_unidad[u][0])))
    respstat_33.sort()

    for u in range(10):    
        respstat_10_u.append(int(str(tuple_decena[9][0])+str(tuple_unidad[u][0])))
    respstat_10_u.sort()


    erase = int(str(tuple_decena[9][0])+str(tuple_unidad[9][0]))
    for d in range(10):
        respstat_d_9.append(int(str(tuple_decena[d][0])+str(tuple_unidad[9][0])))
    respstat_d_9.remove(erase)
    respstat_d_9.sort()

    #print(f"tuple decena: {tuple_decena}"
    #print(f"tuple unidad: {tuple_unidad}")

    os.system('cls' if os.name == 'nt' else 'clear')

    print(f"stat 1-1: {", ".join(f"{num:02d}" for num in respstat_11)}")
    print(f"stat 2-1: {", ".join(f"{num:02d}" for num in respstat_21)}")
    print(f"stat 3-1: {", ".join(f"{num:02d}" for num in respstat_31)}")
    print()
    print(f"stat 1-2: {", ".join(f"{num:02d}" for num in respstat_12)}")
    print(f"stat 2-2: {", ".join(f"{num:02d}" for num in respstat_22)}")
    print(f"stat 3-2: {", ".join(f"{num:02d}" for num in respstat_32)}")
    print()
    print(f"stat 1-3: {", ".join(f"{num:02d}" for num in respstat_13)}")
    print(f"stat 2-3: {", ".join(f"{num:02d}" for num in respstat_23)}")
    print(f"stat 3-3: {", ".join(f"{num:02d}" for num in respstat_33)}")
    print()
    print(f"stat 9-d: {", ".join(f"{num:02d}" for num in respstat_d_9)}")
    print(f"stat 10-u: {", ".join(f"{num:02d}" for num in respstat_10_u)}")

    return Stat2cDTO.Stat2cDto(respstat_11,respstat_21,respstat_31,respstat_12,respstat_22,respstat_32,respstat_13,respstat_23,respstat_33,respstat_d_9,respstat_10_u)