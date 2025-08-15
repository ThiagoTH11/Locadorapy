import sys
from PySide6 import QtCore
from PySide6.QtCore import QCoreApplication
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QApplication, QMainWindow, QMessageBox, QTableWidgetItem)
from Ui_MainWindow import Ui_MainWindow
from clientes import cl_cliente
from veiculos import cl_veiculo
from locacao import cl_locacao

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        # Chama página inicial
        self.Pages.setCurrentWidget(self.pg_home)

        ##############################################################################################
        # Páginas do Sistema
        self.btn_cliente.clicked.connect(lambda: self.Pages.setCurrentWidget(self.pg_tacliente))
        self.btn_veiculo.clicked.connect(lambda: self.Pages.setCurrentWidget(self.pg_tabveiculo))
        self.btn_locacao.clicked.connect(lambda: self.Pages.setCurrentWidget(self.pg_tablocacao))
        self.pushButton.clicked.connect(lambda: self.Pages.setCurrentWidget(self.pg_tabdevolucao))
        ##############################################################################################
        # Ações possíveis
        self.btn_cadastrar.clicked.connect(self.cad_cliente)
        self.btn_cadastrarveiculo.clicked.connect(self.cad_veiculo)
        self.btn_cadastrar_2.clicked.connect(self.cad_locacao)
        self.btn_pesquisar_2.clicked.connect(self.table_clientes)
        self.btn_pesquisar.clicked.connect(self.table_veiculos)
        ##############################################################################################

    def cad_cliente(self):
        cl_cliente.cadastrar(self.txt_nome.text(),
                             self.num_cpf.text(),
                             self.txt_email.text(),
                             self.num_telefone.text())

    def cad_veiculo(self):
        cl_veiculo.cadastrar(self.txt_modelo.text(),
                             self.vlr_diaria.text(),
                             self.txt_placa_5.text(),
                             self.cp_anoveiculo.text(),
                             self.comboBox_categoria.currentText(),
                             self.txt_marca.text())

    def cad_locacao(self):
        cl_locacao.set_finalizar_locacao(self.num_cpf_2.text(),
                                         self.txt_placaveiculo_2.text(),
                                         self.dt_dataretirada.text(),
                                         self.num_diasalugados.text(),
                                         self.dt_devolucaoprev.text(),
                                         self.vlr_totallocacao.text())

    def table_clientes(self):
        cl_cliente.fill_table(self.tw_cdcliente,
                              self.txt_file_4.text(),
                              self.txt_file_2.text())

    def table_veiculos(self):
        cl_veiculo.fill_table(self.tw_listaveiculos,
                              self.comboBox.currentText(),
                              self.txt_disponibilidadebu.text())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()