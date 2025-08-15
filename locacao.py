from database import cl_dataBase
from PySide6.QtWidgets import QMessageBox

class cl_locacao:

    @classmethod
    def set_finalizar_locacao(cls, cpf_cliente, placa, data_retirada, dias_alugados, data_devolucao_prevista, valor_locacao):

        conexao = cl_dataBase.call_dataBase()
        cursor = conexao.cursor()

        get_disponibilidade = f'select count(disponivel) from veiculo where placa = %s and disponivel = %s'
        cursor.execute(get_disponibilidade, (placa, 'N'))

        if cursor.fetchone()[0] > 0:
            erro = True
            text = "Este veículo não está disponivel para locação!"
        else:
            set_locacao = (f'insert into locacao (cpf_cliente, placa, data_retirada, dias_alugados, data_devolucao_prevista, valor_locacao) values (%s, %s, %s, %s, %s, %s)')
            cursor.execute(set_locacao, (cpf_cliente, placa, cls.separa_data(data_retirada), dias_alugados, cls.separa_data(data_devolucao_prevista), valor_locacao))

            set_disponivel = f'update veiculo set disponivel = %s where placa = %s'
            cursor.execute(set_disponivel, ('N', placa))

            conexao.commit()

        if erro:
            message = QMessageBox()
            message.setIcon(QMessageBox.Warning)
            message.setWindowTitle("Aviso")
            message.setText(text)
            message.exec_()

    @classmethod
    def separa_data(data):
        dia, mes, ano = data.split('/')
        return f'{ano}{mes}{dia}'