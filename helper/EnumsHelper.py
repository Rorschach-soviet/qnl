from enum import Enum

class QUINIELA(Enum):
    CIUDAD = 26
    BUENOS_AIRES=27

class SORTEO(Enum):
    PREVIA=5
    PRIMERA=0
    MATUTINA=1
    VESPERTINA=2
    NOCTURNA=3

class SORTEO2(Enum):
    PREVIA=5
    PRIMERA=1
    MATUTINA=2
    VESPERTINA=3
    NOCTURNA=4

class CIFRAS(Enum):
    NUMBER_1C = "number1c"
    NUMBER_2C = "number2c"
    NUMBER_3C = "number3c"
    NUMBER_4C = "number4c"
    UNIDAD_MIL = "unidad_mil"
    CENTENA = "centena"
    DECENA = "decena"

def sorteo_str2value(string):
    if string == 'PR': return 5
    if string == 'PM': return 1
    if string == 'MT': return 2
    if string == 'VT': return 3
    if string == 'NT': return 4
    return None

def sorteo_value2str(value):
    if value == 5: return 'PR'
    if value == 1: return 'PM'
    if value == 2: return 'MT'
    if value == 3: return 'VT'
    if value == 4: return 'NT'
    return None

def quiniela_str2value(string):
    if string == 'CD': return 26
    if string == 'BA': return 27
    return None

def quiniela_value2str(value):
    if value == 26: return 'CD'
    if value == 27: return 'BA'
    return None

def nombre_quiniela(quiniela):
    if quiniela.value == 26:
        return " de la Ciudad"
    elif quiniela.value == 27:
        return " de Buenos Aires"
    return None

def nombre_sorteo(sorteo):
    if sorteo.value == 5:
        return "La previa"
    elif sorteo.value == 0:
        return "La 1ª de la mañana"
    elif sorteo.value == 1:
        return "La matutina"
    elif sorteo.value == 2:
        return "La vespertina"
    elif sorteo.value == 3:
        return "la nocturna"
    return None

def nombre_sorteo2(sorteo):
    if sorteo.value == 5:
        return "La previa"
    elif sorteo.value == 1:
        return "La 1ª de la mañana"
    elif sorteo.value == 2:
        return "La matutina"
    elif sorteo.value == 3:
        return "La vespertina"
    elif sorteo.value == 4:
        return "la nocturna"
    return None

def create_id(quiniela,sorteo,premio):
    return "idQ"+ str(quiniela.value) + "_" + str(sorteo.value) + "_" +"N" + f"{premio:02d}"