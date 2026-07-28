from helper.EnumsHelper import SORTEO2, QUINIELA, CIFRAS
from persistance import CommonRepository
from stats import QnlStatistics
from stats.model import Stat2cDTO


def simulate_2c():
    dto: Stat2cDTO.Stat2cDto= QnlStatistics.stat_2c_v2("2025-07-27", 300, SORTEO2.VESPERTINA, QUINIELA.CIUDAD)
    premios =CommonRepository.get_premio_by_cifra("2025-07-27", "2026-07-27", SORTEO2.VESPERTINA, QUINIELA.CIUDAD, 1, CIFRAS.NUMBER_2C)

    respstat_11  = 0
    respstat_21  = 0
    respstat_31  = 0

    respstat_12  = 0
    respstat_22  = 0
    respstat_32  = 0

    respstat_13  = 0
    respstat_23  = 0
    respstat_33  = 0

    respstat_10_u = 0
    respstat_d_9 = 0

    for l in premios:
        if l in dto.respstat_11:
            respstat_11 = respstat_11 +1
        if l in dto.respstat_12:
            respstat_12 = respstat_12 + 1
        if l in dto.respstat_13:
            respstat_13 = respstat_13 + 1
        if l in dto.respstat_21:
            respstat_21 = respstat_21 +1
        if l in dto.respstat_22:
            respstat_22 = respstat_22 + 1
        if l in dto.respstat_23:
            respstat_23 = respstat_23 + 1
        if l in dto.respstat_31:
            respstat_31 = respstat_31 +1
        if l in dto.respstat_32:
            respstat_32 = respstat_32 + 1
        if l in dto.respstat_33:
            respstat_33 = respstat_33 + 1
        if l in dto.respstat_10_u:
            respstat_10_u = respstat_10_u + 1
        if l in dto.respstat_d_9:
            respstat_d_9 = respstat_d_9 + 1

    print(f"cuenta: {len(premios)}")
    print(f"respstat_11: {respstat_11}")
    print(f"respstat_12: {respstat_12}")
    print(f"respstat_13: {respstat_13}")
    print(f"respstat_21: {respstat_21}")
    print(f"respstat_22: {respstat_22}")
    print(f"respstat_23: {respstat_23}")
    print(f"respstat_31: {respstat_31}")
    print(f"respstat_32: {respstat_32}")
    print(f"respstat_33: {respstat_33}")

    print(f"respstat_10_u: {respstat_10_u}")
    print(f"respstat_d_9: {respstat_d_9}")