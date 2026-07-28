from fetcher import ScrapeService
from helper.EnumsHelper import SORTEO2, QUINIELA
from persistance import CommonRepository
from stats import QnlStatistics, Simulations


def main():
    #ScrapeService.actualizar_db()
    #print(CommonRepository.get_premio("2025-01-02","2026-07-10",SORTEO2.PREVIA,QUINIELA.CIUDAD,1))
    Simulations.simulate_2c()
    #QnlStatistics.stat_2c_v2("2026-07-22",300,SORTEO2.PREVIA,QUINIELA.CIUDAD)

if __name__ == '__main__':
    main() 
