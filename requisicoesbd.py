
from webbrowser import Error

import mysql.connector
from datetime import date


def conecta_banco():

    try:
        conexaoBanco =  mysql.connector.connect(
        host= "localhost",
         user= "root",
         database="locadora_veiculo"
        )

        if conexaoBanco.is_connected():
            return conexaoBanco
        else:
            raise " A conexão com o banco não estabelecida! "

    except Error:
        print(f" Erro ao estabelecer conexão com o banco! ")



def set_cadastra_veiculo(ano, categoria,marca,modelo,placa ):
    conexaoBanco = conecta_banco()
    cursor = conexaoBanco.cursor()

    verif_existencia_veiculo = f'select count(placa) from veiculo where placa = %s'
    cursor.execute(verif_existencia_veiculo, (placa,))

    if cursor.fetchone()[0] > 0:
        print(" Este veiculo já está cadastrado! ")
        raise
    else:
        script = f' insert into veiculo (ano, categoria, disponivel, marca, modelo, placa) values (%s,%s,%s,%s,%s,%s)'
        cursor.execute(script,(ano, categoria,'S', marca,modelo,placa))
        conexaoBanco.commit()



def set_devolucao_veiculo(cpf_cliente):
    conexaoBanco = conecta_banco()
    cursor = conexaoBanco.cursor()

    veiculo_alugado = f'select nvl(id_veiculo,0) from locacao where cliente = %s and data_devolucao is null'
    cursor.execute(veiculo_alugado, cpf_cliente)

    if cursor.fetchone()[0] > 0:
        raise Exception(" Não existe nenhuma devolução pendente para este cliente!")

    id_veiculo = cursor.fetchone()
    #id_locacao = cursor.fetchall('id')
    script = f'update veiculo set disponivel = %s where id_veiculo = %s'
    cursor.execute(script, ('S', id_veiculo[0]))

    script2 = f'update locacao set data_entraga = %s where cliente = %s and data_entrega is null'
    cursor.execute(script2, (date.today(), cpf_cliente))
    conexaoBanco.commit()



def get_veiculos_disponiveis():
    conexao = conecta_banco()
    cursor = conexao.cursor()

    script = f'select * from veiculo where disponibilidade = %s'
    cursor.execute(script, 'S')
    return cursor.fetchall()



def set_cadastra_usuario(nome,cpf,telefone,email):
    conexaoBanco = conecta_banco()
    cursor = conexaoBanco.cursor()

    script = f'insert into cliente (nome,cpf,telefone,email) values(%s,%s,%s,%s)'
    cursor.execute(script,(nome,cpf,telefone,email))
    conexaoBanco.commit()



def set_finalizar_locacao(cliente, data_devolucao_prevista,data_retirada, placa, valor_locacao,veiculo,id_veiculo, cpf_cliente, dias_alugados):
    conexaoBanco = conecta_banco()
    cursor = conexaoBanco.cursor()

    get_disponibilidade = f'select count(disponivel) from veiculo where placa = %s and disponivel = %s'
    cursor.execute(get_disponibilidade,(placa,'N'))

    if cursor.fetchone()[0] > 0:
        print(" Este veículo não está disponivel para locação! ")
        raise
    else:
        set_locacao = (f'insert into locacao (cliente, data_devolucao_prevista, data_retirada, placa, valor_locacao,veiculo,id_veiculo,'
                   f'cpf_cliente, dias_alugados) values (%s, %s, %s, %s, %s, %s, %s, %s, %s)')
        cursor.execute(set_locacao, (cliente, recurso.separa_data(data_devolucao_prevista),recurso.separa_data(data_retirada), placa, valor_locacao,veiculo,id_veiculo, cpf_cliente, dias_alugados))
        set_disponivel = f'update veiculo set disponivel = %s where placa = %s'
        cursor.execute(set_disponivel,('N',placa))

        conexaoBanco.commit()



