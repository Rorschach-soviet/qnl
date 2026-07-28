import sqlite3

connection = sqlite3.connect("./db/qnl.db")
cursor = connection.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS JUGADAS(id INTEGER PRIMARY KEY AUTOINCREMENT,fecha date,quiniela varchar(2), sorteo varchar(2), pos int,number4c int, number_str_4c varchar(4), number3c int, number_str_3c varchar(3), number2c int, number_str_2c varchar(2), number1c int, number_str_1c varchar(1), unidad_mil int, centena int,decena int);")
cursor.execute("CREATE TABLE IF NOT EXISTS REPROCESO(id INTEGER PRIMARY KEY AUTOINCREMENT,fecha date,quiniela varchar(2), sorteo varchar(2));")
connection.commit()

def execute(sql):
    cursor.execute(sql)
    connection.commit()

def execute_query(sql):
    cursor.execute(sql)
    return cursor.fetchall()

def execute_batch(list_sql: list):
    for sql in list_sql:
        cursor.execute(sql)

def close_connection():
    connection.close()


