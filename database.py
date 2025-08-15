import mysql.connector
from PySide6.QtWidgets import QMessageBox
from mysql.connector import errorcode
from pyexpat.errors import messages


class cl_dataBase:
    text: str

    @classmethod
    def call_dataBase(cls):
        try:
            conexao = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='locadora_group3'
            )
        except mysql.connector.Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                text = "O acesso ao banco de dados foi negado."
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                text = "O banco de dados não existe."
            else:
                text = "Erro ao tentar conectar com o bando de dados."
        else:
            if conexao.is_connected():
                return conexao
            else:
                text = "Erro ao tentar conectar com o bando de dados."

        if text:
            message = QMessageBox()
            message.setIcon(QMessageBox.Warning)
            message.setWindowTitle('Erro')
            message.setText(text)
            message.exec_()
