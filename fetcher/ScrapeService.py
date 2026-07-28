import requests
from datetime import date
from bs4 import BeautifulSoup

from helper import NumberHelper, EnumsHelper, DateHelper
from helper.EnumsHelper import QUINIELA, SORTEO2

url = "https://numerosconsuerte.com.ar/quiniela/"


def extract_data(fecha: date, quiniela: QUINIELA):
    html = requests.get(complete_query(quiniela, fecha))
    if html.status_code == 200:
        soup = BeautifulSoup(html.text, "html.parser")
        #TODO: verificar fecha de la pagina con fecha de ejecucion
        fecha_pag = DateHelper.get_fecha_pagina(soup)
        if fecha == fecha_pag:
            for sorteo in SORTEO2:
                parse_pos(soup,fecha.strftime("%Y-%m-%d"), quiniela,sorteo)
    else:
        print(f"hubo un error en la petición url: {html.status_code}")
    #print(NumberHelper.jugada)
    NumberHelper.persist()


def complete_query(quiniela: QUINIELA, fecha: date):
    #TODO arreglar esto
    if fecha == date.today():
        match quiniela:
            case quiniela.CIUDAD:
                return url + "quiniela-nacional-de-hoy"
            case quiniela.BUENOS_AIRES:
                return url + "buenos-aires/quiniela-provincia-de-hoy/"
    else:
        match quiniela:
            case quiniela.CIUDAD:
                return url + f"/ciudad/resultados-ciudad-{fecha.strftime("%d-%m-%Y")}"
            case quiniela.BUENOS_AIRES:
                return url + f"/buenos-aires/resultados-buenos-aires-{fecha.strftime("%d-%m-%Y")}"


def parse_pos(soup, fecha, quiniela: QUINIELA, sorteo: SORTEO2):
    table = soup.find("table", attrs={'data-pizarra-momento': str(sorteo.value)})
    nro1 = table.find("span", attrs={'data-texto': f"momento_dato_1"}).text

    if nro1 == "----":
        NumberHelper.add_to_repro(fecha,quiniela,sorteo)
        return None
    NumberHelper.add(nro1, fecha, EnumsHelper.quiniela_value2str(quiniela.value), EnumsHelper.sorteo_value2str(sorteo.value), 1)

    for n in range(2, 21):
        nro = table.find("span", attrs={'data-texto': f'momento_dato_{str(n)}'}).text
        NumberHelper.add(nro, fecha, EnumsHelper.quiniela_value2str(quiniela.value), EnumsHelper.sorteo_value2str(sorteo.value), n)
    return None

def repro():
    repro = NumberHelper.repro_list()
    for r in repro:
        html = requests.get(complete_query(QUINIELA(EnumsHelper.quiniela_str2value(r.quiniela)), date.strptime(r.fecha,"%Y-%m-%d")))
        if html.status_code == 200:
            soup = BeautifulSoup(html.text, "html.parser")
            table = soup.find("table", attrs={'data-pizarra-momento': str(EnumsHelper.sorteo_str2value(r.sorteo))})
            nro1 = table.find("span", attrs={'data-texto': f"momento_dato_1"}).text
            if nro1 != "----":
                for n in range(1, 21):
                    nro = table.find("span", attrs={'data-texto': f'momento_dato_{str(n)}'}).text
                    NumberHelper.add(nro, r.fecha, r.quiniela,
                                     r.sorteo, n)
                NumberHelper.persist()
                NumberHelper.delete_repro_entry(r.id)
                #Si despues de una semana sigue sin actualizar se elimina.
            if (date.today() - (date.strptime(r.fecha,"%Y-%m-%d"))).days > 7: NumberHelper.delete_repro_entry(r.id)
        else:
            print(f"hubo un error en la petición url: {html.status_code}")


def actualizar_db():
    repro()
    date_list = DateHelper.get_date_list()
    i = 0
    for d in date_list:
        extract_data(date.fromisoformat(d),QUINIELA.CIUDAD)
        extract_data(date.fromisoformat(d), QUINIELA.BUENOS_AIRES)
        print(f"\ractualizando: {((i+1)/len(date_list))*100}%", end="", flush=True)
        i = i +1
    print("\nactualizado!")
