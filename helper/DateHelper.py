from datetime import date, datetime
import pandas as pd
from persistance import CommonRepository
import locale


def get_date_list():
    start_date= CommonRepository.get_last_date()
    if start_date is None:
        start_date = "2006-01-02"
    all_dates =pd.date_range(start=str(start_date), end=f"{datetime.now():%Y-%m-%d}")
    return [d.date().isoformat() for d in all_dates if d.weekday() <6][1:]

def get_fecha_pagina(soup):
    fecha_titulo = soup.find("p", attrs={'class': 'last-updated-archivada'})
    if fecha_titulo is None: fecha_titulo = soup.find("p", attrs={'class': 'last-updated'})
    return __get_fecha_pagina__(fecha_titulo.text)

def __get_fecha_pagina__(texto):
    locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')
    fecha_texto = texto.replace("Resultados del ", "")
    return date.strptime(fecha_texto, "%A %d de %B de %Y")

def fecha_existe(fecha):
    return 1 if CommonRepository.check_date(fecha) >0 else 0