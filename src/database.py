import sqlite3
from datetime import datetime

def init_db():
    connection = sqlite3.connect('empresa_fake.db')

    init_cursor = connection.cursor()

    init_cursor.execute(''' 
        create table if not exists monitoramento(
            id integer primary key autoincrement,
            arquivo_orig text,
            arquivo_dest text,
            data_hora text,
            status text,
            tipo_arquivo text,
            mensagem text)
    ''')

    connection.commit()
    connection.close()

def log_processamento(orig, dest, status, tipo_arq, msg):
    connection = sqlite3.connect('empresa_fake.db')

    init_cursor = connection.cursor()

    data_hora = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    init_cursor.execute('''
        insert into monitoramento (arquivo_orig, arquivo_dest, data_hora, status, tipo_arquivo, mensagem)
        values (?, ?, ?, ?, ?, ?)
    ''', (orig, dest, data_hora, status, tipo_arq, msg))

    connection.commit()
    connection.close()