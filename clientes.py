from PySide6.QtWidgets import QTreeWidgetItem
from database import cl_dataBase
from PySide6.QtWidgets import QMessageBox
import mysql.connector
from mysql.connector import errorcode

class cl_cliente:
    @classmethod
    def cadastrar(cls, nome, cpf, email, telefone):
        text: str
        erro = False

        if nome == "":
            erro = True
            text = "Preencher todos os campos!"
        elif cpf == "":
            erro = True
            text = "Preencher todos os campos!"
        elif email == "":
            erro = True
            text = "Preencher todos os campos!"
        elif telefone == "":
            erro = True
            text = "Preencher todos os campos!"
        else:
            cpf_lmp = cpf.replace(".", "").replace("-", "")
            tel_lmp = telefone.replace("(", "").replace(")", "").replace("-", "")

            conexao = cl_dataBase.call_dataBase()

            if conexao.is_connected():
                cursor = conexao.cursor()

                verif_cpf = f'select count(cpf) from cliente where cpf = %s'
                cursor.execute(verif_cpf, (cpf_lmp,))

                if cursor.fetchone()[0] > 0:
                    erro = True
                    text = f"O CPF {cpf} já está cadastrado!"
                else:
                    create_row = "INSERT INTO cliente (cpf, email, nome, telefone) VALUES (%s, %s, %s, %s)"
                    values_row = (cpf_lmp, email, nome, tel_lmp)

                    cursor.execute(create_row, values_row)
                    conexao.commit()

                    message = QMessageBox()
                    message.setIcon(QMessageBox.Information)
                    message.setWindowTitle("Sucesso")
                    message.setText("Cliente cadastrado com sucesso!")
                    message.exec_()

                cursor.close()

        if erro:
            message = QMessageBox()
            message.setIcon(QMessageBox.Warning)
            message.setWindowTitle("Aviso")
            message.setText(text)
            message.exec_()

    @classmethod
    def fill_table(cls, table, nome, cpf):
        lista = []

        conexao = cl_dataBase.call_dataBase()

        table.clear()

        if conexao.is_connected():
            cursor = conexao.cursor()

            cpf_lmp = cpf.replace(".", "").replace("-", "")

            if nome == '' and cpf_lmp == '':
                get_rows = f'select nome, cpf, email, telefone from cliente'
                cursor.execute(get_rows)
            else:
                get_rows = f'select nome, cpf, email, telefone from cliente where (nome = %s and cpf = %s) or (nome = %s or cpf = %s)'
                cursor.execute(get_rows, (nome, cpf_lmp, nome, cpf_lmp))

            for i in cursor.fetchall():
                lista.append(QTreeWidgetItem(table, i))

            cursor.close()
            root = table.invisibleRootItem()

            for i in range(root.childCount()):
                item = root.child(i)
                cpf_input = item.text(1)
                cpf_output = f"{cpf_input[:3]}.{cpf_input[3:6]}.{cpf_input[6:9]}-{cpf_input[9:]}"
                item.setText(1, cpf_output)
                tel_input = item.text(3)
                tel_output = f"({tel_input[:2]}){tel_input[2:7]}-{tel_input[7:]}"
                item.setText(3, tel_output)

            for i in range(1, 4):
                table.resizeColumnToContents(i)

            table.setSortingEnabled(True)