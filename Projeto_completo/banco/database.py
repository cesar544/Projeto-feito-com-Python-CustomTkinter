import psycopg2

def conectar():
    conexao = psycopg2.connect(
        host='localhost',
        database='sistema',
        user='postgres',
        password='200912'
    )

    return conexao

def cadastrar_usuario(usuario, senha):
    conexao = conectar()

    cursor = conexao.cursor()

    sql = '''
INSERT INTO usuarios(usuario, senha)
VALUES (%s, %s)
'''

    cursor.execute(sql, (usuario, senha))

    conexao.commit()

    cursor.close()
    conexao.close()

def verificar_login(usuario, senha):
    conexao = conectar()

    cursor = conexao.cursor()

    sql = '''
    SELECT * FROM usuarios
    WHERE usuario = %s AND senha = %s
    '''

    cursor.execute(sql, (usuario, senha))

    resultado = cursor.fetchone()

    cursor.close()
    conexao.close()

    return resultado