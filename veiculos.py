from PySide6.QtWidgets import QTreeWidgetItem
from database import cl_dataBase
from PySide6.QtWidgets import QMessageBox

class cl_veiculo:
    @classmethod
    def cadastrar(cls, modelo, valor_dia, placa, ano, categoria, marca):
        text: str
        erro = False

        if modelo == "":
            erro = True
            text = "Preencher todos os campos!"
        elif valor_dia == "":
            erro = True
            text = "Preencher todos os campos!"
        elif placa == "":
            erro = True
            text = "Preencher todos os campos!"
        elif ano == "":
            erro = True
            text = "Preencher todos os campos!"
        elif categoria == "":
            erro = True
            text = "Preencher todos os campos!"
        elif marca == "":
            erro = True
            text = "Preencher todos os campos!"
        else:
            conexao = cl_dataBase.call_dataBase()

            if conexao.is_connected():
                cursor = conexao.cursor()

                verif_placa = f'select count(placa) from veiculo where placa = %s'
                cursor.execute(verif_placa, (placa,))

                if cursor.fetchone()[0] > 0:
                    erro = True
                    text = f"A Placa {placa} já está cadastrada!"
                else:
                    valor_dia = valor_dia.replace(",", ".")

                    create_row = f' insert into veiculo (ano, categoria, disponivel, marca, modelo, placa, valor_diaria) values (%s,%s,%s,%s,%s,%s,%s)'
                    cursor.execute(create_row, (ano, categoria, 'S', marca, modelo, placa, float(valor_dia)))
                    conexao.commit()

                    message = QMessageBox()
                    message.setIcon(QMessageBox.Information)
                    message.setWindowTitle("Sucesso")
                    message.setText("Veículo cadastrado com sucesso!")
                    message.exec_()

                cursor.close()

        if erro:
            message = QMessageBox()
            message.setIcon(QMessageBox.Warning)
            message.setWindowTitle("Aviso")
            message.setText(text)
            message.exec_()

    @classmethod
    def fill_table(cls, table, categoria, disponibilidade):
        lista = []

        conexao = cl_dataBase.call_dataBase()

        table.clear()

        if conexao.is_connected():
            cursor = conexao.cursor()

            if disponibilidade == '':
                get_rows = (f'select modelo, marca, cast(valor_diaria as varchar(13))as valor_diaria_str, placa, cast(ano as varchar(11)) as ano_str, disponivel, categoria from veiculo where categoria = %s')
                cursor.execute(get_rows, (categoria,))
            else:
                get_rows = (f'select modelo, marca, cast(valor_diaria as varchar(13))as valor_diaria_str, placa, cast(ano as varchar(11)) as ano_str, disponivel, categoria from veiculo where categoria = %s and disponivel = %s')
                cursor.execute(get_rows, (categoria, disponibilidade))

            for i in cursor.fetchall():
                lista.append(QTreeWidgetItem(table, i))

            cursor.close()

            for i in range(1, 6):
                table.resizeColumnToContents(i)

            table.setSortingEnabled(True)