# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Interface_att.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QStackedWidget, QTabWidget,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1152, 900)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btn_cliente = QPushButton(self.frame)
        self.btn_cliente.setObjectName(u"btn_cliente")

        self.horizontalLayout.addWidget(self.btn_cliente)

        self.btn_veiculo = QPushButton(self.frame)
        self.btn_veiculo.setObjectName(u"btn_veiculo")

        self.horizontalLayout.addWidget(self.btn_veiculo)

        self.btn_locacao = QPushButton(self.frame)
        self.btn_locacao.setObjectName(u"btn_locacao")

        self.horizontalLayout.addWidget(self.btn_locacao)

        self.pushButton = QPushButton(self.frame)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.frame)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayout.addWidget(self.pushButton_2)


        self.verticalLayout.addWidget(self.frame)

        self.Pages = QStackedWidget(self.centralwidget)
        self.Pages.setObjectName(u"Pages")
        self.pg_home = QWidget()
        self.pg_home.setObjectName(u"pg_home")
        self.label = QLabel(self.pg_home)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(-1, -1, 1131, 821))
        self.label.setStyleSheet(u"background-color: rgb(255, 255, 255, 255);")
        self.Pages.addWidget(self.pg_home)
        self.pg_tabveiculo = QWidget()
        self.pg_tabveiculo.setObjectName(u"pg_tabveiculo")
        self.Tabelas_5 = QTabWidget(self.pg_tabveiculo)
        self.Tabelas_5.setObjectName(u"Tabelas_5")
        self.Tabelas_5.setGeometry(QRect(290, 80, 561, 611))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Tabelas_5.sizePolicy().hasHeightForWidth())
        self.Tabelas_5.setSizePolicy(sizePolicy)
        self.widget = QWidget()
        self.widget.setObjectName(u"widget")
        self.verticalLayout_4 = QVBoxLayout(self.widget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_145 = QLabel(self.widget)
        self.label_145.setObjectName(u"label_145")

        self.verticalLayout_4.addWidget(self.label_145)

        self.label_151 = QLabel(self.widget)
        self.label_151.setObjectName(u"label_151")

        self.verticalLayout_4.addWidget(self.label_151)

        self.txt_modelo = QLineEdit(self.widget)
        self.txt_modelo.setObjectName(u"txt_modelo")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.txt_modelo.sizePolicy().hasHeightForWidth())
        self.txt_modelo.setSizePolicy(sizePolicy1)

        self.verticalLayout_4.addWidget(self.txt_modelo)

        self.label_152 = QLabel(self.widget)
        self.label_152.setObjectName(u"label_152")

        self.verticalLayout_4.addWidget(self.label_152)

        self.vlr_diaria = QLineEdit(self.widget)
        self.vlr_diaria.setObjectName(u"vlr_diaria")
        sizePolicy1.setHeightForWidth(self.vlr_diaria.sizePolicy().hasHeightForWidth())
        self.vlr_diaria.setSizePolicy(sizePolicy1)

        self.verticalLayout_4.addWidget(self.vlr_diaria)

        self.label_144 = QLabel(self.widget)
        self.label_144.setObjectName(u"label_144")

        self.verticalLayout_4.addWidget(self.label_144)

        self.txt_placa_5 = QLineEdit(self.widget)
        self.txt_placa_5.setObjectName(u"txt_placa_5")
        sizePolicy1.setHeightForWidth(self.txt_placa_5.sizePolicy().hasHeightForWidth())
        self.txt_placa_5.setSizePolicy(sizePolicy1)

        self.verticalLayout_4.addWidget(self.txt_placa_5)

        self.label_147 = QLabel(self.widget)
        self.label_147.setObjectName(u"label_147")

        self.verticalLayout_4.addWidget(self.label_147)

        self.cp_anoveiculo = QLineEdit(self.widget)
        self.cp_anoveiculo.setObjectName(u"cp_anoveiculo")
        sizePolicy1.setHeightForWidth(self.cp_anoveiculo.sizePolicy().hasHeightForWidth())
        self.cp_anoveiculo.setSizePolicy(sizePolicy1)

        self.verticalLayout_4.addWidget(self.cp_anoveiculo)

        self.label_154 = QLabel(self.widget)
        self.label_154.setObjectName(u"label_154")

        self.verticalLayout_4.addWidget(self.label_154)

        self.comboBox_categoria = QComboBox(self.widget)
        self.comboBox_categoria.addItem("")
        self.comboBox_categoria.addItem("")
        self.comboBox_categoria.addItem("")
        self.comboBox_categoria.addItem("")
        self.comboBox_categoria.addItem("")
        self.comboBox_categoria.setObjectName(u"comboBox_categoria")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.comboBox_categoria.sizePolicy().hasHeightForWidth())
        self.comboBox_categoria.setSizePolicy(sizePolicy2)
        self.comboBox_categoria.setEditable(True)
        self.comboBox_categoria.setIconSize(QSize(10, 10))

        self.verticalLayout_4.addWidget(self.comboBox_categoria)

        self.label_153 = QLabel(self.widget)
        self.label_153.setObjectName(u"label_153")

        self.verticalLayout_4.addWidget(self.label_153)

        self.comboBox_marca = QComboBox(self.widget)
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.addItem("")
        self.comboBox_marca.setObjectName(u"comboBox_marca")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.comboBox_marca.sizePolicy().hasHeightForWidth())
        self.comboBox_marca.setSizePolicy(sizePolicy3)
        self.comboBox_marca.setEditable(True)

        self.verticalLayout_4.addWidget(self.comboBox_marca)

        self.label_4 = QLabel(self.widget)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_4.addWidget(self.label_4)

        self.horizontalLayout_138 = QHBoxLayout()
        self.horizontalLayout_138.setObjectName(u"horizontalLayout_138")
        self.label_149 = QLabel(self.widget)
        self.label_149.setObjectName(u"label_149")

        self.horizontalLayout_138.addWidget(self.label_149)

        self.btn_cadastrarveiculo = QPushButton(self.widget)
        self.btn_cadastrarveiculo.setObjectName(u"btn_cadastrarveiculo")

        self.horizontalLayout_138.addWidget(self.btn_cadastrarveiculo)

        self.label_150 = QLabel(self.widget)
        self.label_150.setObjectName(u"label_150")

        self.horizontalLayout_138.addWidget(self.label_150)


        self.verticalLayout_4.addLayout(self.horizontalLayout_138)

        self.label_2 = QLabel(self.widget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_4.addWidget(self.label_2)

        self.Tabelas_5.addTab(self.widget, "")
        self.widget1 = QWidget()
        self.widget1.setObjectName(u"widget1")
        self.verticalLayout_10 = QVBoxLayout(self.widget1)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.txt_file = QLineEdit(self.widget1)
        self.txt_file.setObjectName(u"txt_file")

        self.horizontalLayout_9.addWidget(self.txt_file)

        self.btn_pesquisar = QPushButton(self.widget1)
        self.btn_pesquisar.setObjectName(u"btn_pesquisar")

        self.horizontalLayout_9.addWidget(self.btn_pesquisar)


        self.verticalLayout_10.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_5 = QLabel(self.widget1)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout_11.addWidget(self.label_5)

        self.tw_listaveiculos = QTreeWidget(self.widget1)
        self.tw_listaveiculos.setObjectName(u"tw_listaveiculos")

        self.verticalLayout_11.addWidget(self.tw_listaveiculos)


        self.horizontalLayout_11.addLayout(self.verticalLayout_11)


        self.verticalLayout_10.addLayout(self.horizontalLayout_11)

        self.Tabelas_5.addTab(self.widget1, "")
        self.Pages.addWidget(self.pg_tabveiculo)
        self.pg_tacliente = QWidget()
        self.pg_tacliente.setObjectName(u"pg_tacliente")
        self.Tabelas = QTabWidget(self.pg_tacliente)
        self.Tabelas.setObjectName(u"Tabelas")
        self.Tabelas.setGeometry(QRect(290, 70, 561, 611))
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.Tabelas.sizePolicy().hasHeightForWidth())
        self.Tabelas.setSizePolicy(sizePolicy4)
        self.widget2 = QWidget()
        self.widget2.setObjectName(u"widget2")
        self.verticalLayout_2 = QVBoxLayout(self.widget2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.frame_2 = QFrame(self.widget2)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_98 = QLabel(self.frame_2)
        self.label_98.setObjectName(u"label_98")
        self.label_98.setEnabled(True)
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.label_98.sizePolicy().hasHeightForWidth())
        self.label_98.setSizePolicy(sizePolicy5)

        self.horizontalLayout_4.addWidget(self.label_98)


        self.verticalLayout_2.addWidget(self.frame_2)

        self.label_137 = QLabel(self.widget2)
        self.label_137.setObjectName(u"label_137")

        self.verticalLayout_2.addWidget(self.label_137)

        self.txt_nome = QLineEdit(self.widget2)
        self.txt_nome.setObjectName(u"txt_nome")

        self.verticalLayout_2.addWidget(self.txt_nome)

        self.label_138 = QLabel(self.widget2)
        self.label_138.setObjectName(u"label_138")

        self.verticalLayout_2.addWidget(self.label_138)

        self.num_cpf = QLineEdit(self.widget2)
        self.num_cpf.setObjectName(u"num_cpf")
        sizePolicy1.setHeightForWidth(self.num_cpf.sizePolicy().hasHeightForWidth())
        self.num_cpf.setSizePolicy(sizePolicy1)

        self.verticalLayout_2.addWidget(self.num_cpf)

        self.label_139 = QLabel(self.widget2)
        self.label_139.setObjectName(u"label_139")

        self.verticalLayout_2.addWidget(self.label_139)

        self.txt_email = QLineEdit(self.widget2)
        self.txt_email.setObjectName(u"txt_email")

        self.verticalLayout_2.addWidget(self.txt_email)

        self.label_141 = QLabel(self.widget2)
        self.label_141.setObjectName(u"label_141")

        self.verticalLayout_2.addWidget(self.label_141)

        self.num_telefone = QLineEdit(self.widget2)
        self.num_telefone.setObjectName(u"num_telefone")
        sizePolicy1.setHeightForWidth(self.num_telefone.sizePolicy().hasHeightForWidth())
        self.num_telefone.setSizePolicy(sizePolicy1)

        self.verticalLayout_2.addWidget(self.num_telefone)

        self.label_260 = QLabel(self.widget2)
        self.label_260.setObjectName(u"label_260")

        self.verticalLayout_2.addWidget(self.label_260)

        self.horizontalLayout_133 = QHBoxLayout()
        self.horizontalLayout_133.setObjectName(u"horizontalLayout_133")
        self.horizontalLayout_133.setContentsMargins(-1, -1, -1, 0)
        self.label_142 = QLabel(self.widget2)
        self.label_142.setObjectName(u"label_142")

        self.horizontalLayout_133.addWidget(self.label_142)

        self.btn_cadastrar = QPushButton(self.widget2)
        self.btn_cadastrar.setObjectName(u"btn_cadastrar")

        self.horizontalLayout_133.addWidget(self.btn_cadastrar)

        self.label_143 = QLabel(self.widget2)
        self.label_143.setObjectName(u"label_143")

        self.horizontalLayout_133.addWidget(self.label_143)


        self.verticalLayout_2.addLayout(self.horizontalLayout_133)

        self.Tabelas.addTab(self.widget2, "")
        self.widget3 = QWidget()
        self.widget3.setObjectName(u"widget3")
        self.verticalLayout_7 = QVBoxLayout(self.widget3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.txt_file_2 = QLineEdit(self.widget3)
        self.txt_file_2.setObjectName(u"txt_file_2")

        self.horizontalLayout_5.addWidget(self.txt_file_2)

        self.btn_pesquisar_2 = QPushButton(self.widget3)
        self.btn_pesquisar_2.setObjectName(u"btn_pesquisar_2")

        self.horizontalLayout_5.addWidget(self.btn_pesquisar_2)


        self.verticalLayout_7.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_3 = QLabel(self.widget3)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_6.addWidget(self.label_3)

        self.tw_cdcliente = QTreeWidget(self.widget3)
        self.tw_cdcliente.setObjectName(u"tw_cdcliente")

        self.verticalLayout_6.addWidget(self.tw_cdcliente)


        self.horizontalLayout_6.addLayout(self.verticalLayout_6)


        self.verticalLayout_7.addLayout(self.horizontalLayout_6)

        self.Tabelas.addTab(self.widget3, "")
        self.Pages.addWidget(self.pg_tacliente)
        self.pg_tablocacao = QWidget()
        self.pg_tablocacao.setObjectName(u"pg_tablocacao")
        self.Tabelas_6 = QTabWidget(self.pg_tablocacao)
        self.Tabelas_6.setObjectName(u"Tabelas_6")
        self.Tabelas_6.setGeometry(QRect(290, 70, 561, 611))
        sizePolicy.setHeightForWidth(self.Tabelas_6.sizePolicy().hasHeightForWidth())
        self.Tabelas_6.setSizePolicy(sizePolicy)
        self.widget4 = QWidget()
        self.widget4.setObjectName(u"widget4")
        self.verticalLayout_3 = QVBoxLayout(self.widget4)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_170 = QLabel(self.widget4)
        self.label_170.setObjectName(u"label_170")

        self.verticalLayout_3.addWidget(self.label_170)

        self.label_257 = QLabel(self.widget4)
        self.label_257.setObjectName(u"label_257")

        self.verticalLayout_3.addWidget(self.label_257)

        self.num_cpf_2 = QLineEdit(self.widget4)
        self.num_cpf_2.setObjectName(u"num_cpf_2")
        self.num_cpf_2.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.num_cpf_2.sizePolicy().hasHeightForWidth())
        self.num_cpf_2.setSizePolicy(sizePolicy1)
        self.num_cpf_2.setReadOnly(False)

        self.verticalLayout_3.addWidget(self.num_cpf_2)

        self.label_256 = QLabel(self.widget4)
        self.label_256.setObjectName(u"label_256")

        self.verticalLayout_3.addWidget(self.label_256)

        self.txt_placaveiculo_2 = QLineEdit(self.widget4)
        self.txt_placaveiculo_2.setObjectName(u"txt_placaveiculo_2")
        self.txt_placaveiculo_2.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.txt_placaveiculo_2.sizePolicy().hasHeightForWidth())
        self.txt_placaveiculo_2.setSizePolicy(sizePolicy1)
        self.txt_placaveiculo_2.setReadOnly(False)

        self.verticalLayout_3.addWidget(self.txt_placaveiculo_2)

        self.label_237 = QLabel(self.widget4)
        self.label_237.setObjectName(u"label_237")

        self.verticalLayout_3.addWidget(self.label_237)

        self.dt_dataretirada = QLineEdit(self.widget4)
        self.dt_dataretirada.setObjectName(u"dt_dataretirada")
        sizePolicy1.setHeightForWidth(self.dt_dataretirada.sizePolicy().hasHeightForWidth())
        self.dt_dataretirada.setSizePolicy(sizePolicy1)

        self.verticalLayout_3.addWidget(self.dt_dataretirada)

        self.label_246 = QLabel(self.widget4)
        self.label_246.setObjectName(u"label_246")

        self.verticalLayout_3.addWidget(self.label_246)

        self.num_diasalugados = QLineEdit(self.widget4)
        self.num_diasalugados.setObjectName(u"num_diasalugados")
        sizePolicy1.setHeightForWidth(self.num_diasalugados.sizePolicy().hasHeightForWidth())
        self.num_diasalugados.setSizePolicy(sizePolicy1)

        self.verticalLayout_3.addWidget(self.num_diasalugados)

        self.label_244 = QLabel(self.widget4)
        self.label_244.setObjectName(u"label_244")

        self.verticalLayout_3.addWidget(self.label_244)

        self.dt_devolucaoprev = QLineEdit(self.widget4)
        self.dt_devolucaoprev.setObjectName(u"dt_devolucaoprev")
        sizePolicy1.setHeightForWidth(self.dt_devolucaoprev.sizePolicy().hasHeightForWidth())
        self.dt_devolucaoprev.setSizePolicy(sizePolicy1)
        self.dt_devolucaoprev.setReadOnly(True)

        self.verticalLayout_3.addWidget(self.dt_devolucaoprev)

        self.label_250 = QLabel(self.widget4)
        self.label_250.setObjectName(u"label_250")

        self.verticalLayout_3.addWidget(self.label_250)

        self.vlr_totallocacao = QLineEdit(self.widget4)
        self.vlr_totallocacao.setObjectName(u"vlr_totallocacao")
        self.vlr_totallocacao.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.vlr_totallocacao.sizePolicy().hasHeightForWidth())
        self.vlr_totallocacao.setSizePolicy(sizePolicy1)
        self.vlr_totallocacao.setReadOnly(False)

        self.verticalLayout_3.addWidget(self.vlr_totallocacao)

        self.label_258 = QLabel(self.widget4)
        self.label_258.setObjectName(u"label_258")

        self.verticalLayout_3.addWidget(self.label_258)

        self.label_245 = QLabel(self.widget4)
        self.label_245.setObjectName(u"label_245")

        self.verticalLayout_3.addWidget(self.label_245)

        self.horizontalLayout_229 = QHBoxLayout()
        self.horizontalLayout_229.setSpacing(6)
        self.horizontalLayout_229.setObjectName(u"horizontalLayout_229")
        self.horizontalLayout_229.setContentsMargins(-1, 0, -1, 0)
        self.label_251 = QLabel(self.widget4)
        self.label_251.setObjectName(u"label_251")

        self.horizontalLayout_229.addWidget(self.label_251)

        self.btn_cadastrar_2 = QPushButton(self.widget4)
        self.btn_cadastrar_2.setObjectName(u"btn_cadastrar_2")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.btn_cadastrar_2.sizePolicy().hasHeightForWidth())
        self.btn_cadastrar_2.setSizePolicy(sizePolicy6)

        self.horizontalLayout_229.addWidget(self.btn_cadastrar_2)

        self.label_252 = QLabel(self.widget4)
        self.label_252.setObjectName(u"label_252")

        self.horizontalLayout_229.addWidget(self.label_252)


        self.verticalLayout_3.addLayout(self.horizontalLayout_229)

        self.Tabelas_6.addTab(self.widget4, "")
        self.widget5 = QWidget()
        self.widget5.setObjectName(u"widget5")
        self.verticalLayout_13 = QVBoxLayout(self.widget5)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.horizontalLayout_150 = QHBoxLayout()
        self.horizontalLayout_150.setObjectName(u"horizontalLayout_150")
        self.txt_file_3 = QLineEdit(self.widget5)
        self.txt_file_3.setObjectName(u"txt_file_3")

        self.horizontalLayout_150.addWidget(self.txt_file_3)

        self.btn_pesquisar_3 = QPushButton(self.widget5)
        self.btn_pesquisar_3.setObjectName(u"btn_pesquisar_3")

        self.horizontalLayout_150.addWidget(self.btn_pesquisar_3)


        self.verticalLayout_13.addLayout(self.horizontalLayout_150)

        self.horizontalLayout_151 = QHBoxLayout()
        self.horizontalLayout_151.setObjectName(u"horizontalLayout_151")
        self.verticalLayout_58 = QVBoxLayout()
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.label_163 = QLabel(self.widget5)
        self.label_163.setObjectName(u"label_163")

        self.verticalLayout_58.addWidget(self.label_163)

        self.tw_cdlocacao = QTreeWidget(self.widget5)
        self.tw_cdlocacao.setObjectName(u"tw_cdlocacao")

        self.verticalLayout_58.addWidget(self.tw_cdlocacao)


        self.horizontalLayout_151.addLayout(self.verticalLayout_58)


        self.verticalLayout_13.addLayout(self.horizontalLayout_151)

        self.Tabelas_6.addTab(self.widget5, "")
        self.Pages.addWidget(self.pg_tablocacao)
        self.pg_tabdevolucao = QWidget()
        self.pg_tabdevolucao.setObjectName(u"pg_tabdevolucao")
        self.Tabelas_7 = QTabWidget(self.pg_tabdevolucao)
        self.Tabelas_7.setObjectName(u"Tabelas_7")
        self.Tabelas_7.setGeometry(QRect(300, 70, 561, 611))
        sizePolicy.setHeightForWidth(self.Tabelas_7.sizePolicy().hasHeightForWidth())
        self.Tabelas_7.setSizePolicy(sizePolicy)
        self.widget_2 = QWidget()
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_14 = QVBoxLayout(self.widget_2)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.label_171 = QLabel(self.widget_2)
        self.label_171.setObjectName(u"label_171")

        self.verticalLayout_14.addWidget(self.label_171)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.cp_datadevolucao = QLabel(self.widget_2)
        self.cp_datadevolucao.setObjectName(u"cp_datadevolucao")

        self.verticalLayout_5.addWidget(self.cp_datadevolucao)

        self.lineEdit = QLineEdit(self.widget_2)
        self.lineEdit.setObjectName(u"lineEdit")
        sizePolicy1.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy1)
        self.lineEdit.setMinimumSize(QSize(17, 17))

        self.verticalLayout_5.addWidget(self.lineEdit)


        self.verticalLayout_14.addLayout(self.verticalLayout_5)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(-1, -1, -1, 15)
        self.label_247 = QLabel(self.widget_2)
        self.label_247.setObjectName(u"label_247")

        self.verticalLayout_9.addWidget(self.label_247)

        self.num_cpfcliente = QLineEdit(self.widget_2)
        self.num_cpfcliente.setObjectName(u"num_cpfcliente")
        sizePolicy1.setHeightForWidth(self.num_cpfcliente.sizePolicy().hasHeightForWidth())
        self.num_cpfcliente.setSizePolicy(sizePolicy1)

        self.verticalLayout_9.addWidget(self.num_cpfcliente)


        self.verticalLayout_14.addLayout(self.verticalLayout_9)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_253 = QLabel(self.widget_2)
        self.label_253.setObjectName(u"label_253")

        self.verticalLayout_12.addWidget(self.label_253)

        self.txt_placaveiculo = QLineEdit(self.widget_2)
        self.txt_placaveiculo.setObjectName(u"txt_placaveiculo")
        sizePolicy1.setHeightForWidth(self.txt_placaveiculo.sizePolicy().hasHeightForWidth())
        self.txt_placaveiculo.setSizePolicy(sizePolicy1)

        self.verticalLayout_12.addWidget(self.txt_placaveiculo)


        self.verticalLayout_14.addLayout(self.verticalLayout_12)

        self.label_249 = QLabel(self.widget_2)
        self.label_249.setObjectName(u"label_249")

        self.verticalLayout_14.addWidget(self.label_249)

        self.horizontalLayout_231 = QHBoxLayout()
        self.horizontalLayout_231.setObjectName(u"horizontalLayout_231")
        self.horizontalLayout_231.setContentsMargins(-1, -1, 0, 0)
        self.label_254 = QLabel(self.widget_2)
        self.label_254.setObjectName(u"label_254")

        self.horizontalLayout_231.addWidget(self.label_254)

        self.btn_registrar = QPushButton(self.widget_2)
        self.btn_registrar.setObjectName(u"btn_registrar")

        self.horizontalLayout_231.addWidget(self.btn_registrar)

        self.label_255 = QLabel(self.widget_2)
        self.label_255.setObjectName(u"label_255")

        self.horizontalLayout_231.addWidget(self.label_255)


        self.verticalLayout_14.addLayout(self.horizontalLayout_231)

        self.Tabelas_7.addTab(self.widget_2, "")
        self.Pages.addWidget(self.pg_tabdevolucao)
        self.pg_tabhistorico = QWidget()
        self.pg_tabhistorico.setObjectName(u"pg_tabhistorico")
        self.Tabelas_8 = QTabWidget(self.pg_tabhistorico)
        self.Tabelas_8.setObjectName(u"Tabelas_8")
        self.Tabelas_8.setGeometry(QRect(290, 70, 561, 611))
        sizePolicy.setHeightForWidth(self.Tabelas_8.sizePolicy().hasHeightForWidth())
        self.Tabelas_8.setSizePolicy(sizePolicy)
        self.widget_3 = QWidget()
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_8 = QVBoxLayout(self.widget_3)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_172 = QLabel(self.widget_3)
        self.label_172.setObjectName(u"label_172")

        self.verticalLayout_8.addWidget(self.label_172)

        self.cp_periodolocacao = QLabel(self.widget_3)
        self.cp_periodolocacao.setObjectName(u"cp_periodolocacao")

        self.verticalLayout_8.addWidget(self.cp_periodolocacao)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.dt_datalocacaoinicial = QLineEdit(self.widget_3)
        self.dt_datalocacaoinicial.setObjectName(u"dt_datalocacaoinicial")

        self.horizontalLayout_12.addWidget(self.dt_datalocacaoinicial)

        self.label_6 = QLabel(self.widget_3)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_12.addWidget(self.label_6)

        self.dt_datafinal = QLineEdit(self.widget_3)
        self.dt_datafinal.setObjectName(u"dt_datafinal")

        self.horizontalLayout_12.addWidget(self.dt_datafinal)


        self.verticalLayout_8.addLayout(self.horizontalLayout_12)

        self.label_248 = QLabel(self.widget_3)
        self.label_248.setObjectName(u"label_248")

        self.verticalLayout_8.addWidget(self.label_248)

        self.num_cpfcliente_2 = QLineEdit(self.widget_3)
        self.num_cpfcliente_2.setObjectName(u"num_cpfcliente_2")
        sizePolicy1.setHeightForWidth(self.num_cpfcliente_2.sizePolicy().hasHeightForWidth())
        self.num_cpfcliente_2.setSizePolicy(sizePolicy1)

        self.verticalLayout_8.addWidget(self.num_cpfcliente_2)

        self.horizontalLayout_233 = QHBoxLayout()
        self.horizontalLayout_233.setObjectName(u"horizontalLayout_233")
        self.horizontalLayout_233.setContentsMargins(-1, -1, -1, 0)
        self.cp_buscar = QLabel(self.widget_3)
        self.cp_buscar.setObjectName(u"cp_buscar")

        self.horizontalLayout_233.addWidget(self.cp_buscar)

        self.btn_buscar = QPushButton(self.widget_3)
        self.btn_buscar.setObjectName(u"btn_buscar")

        self.horizontalLayout_233.addWidget(self.btn_buscar)

        self.label_259 = QLabel(self.widget_3)
        self.label_259.setObjectName(u"label_259")

        self.horizontalLayout_233.addWidget(self.label_259)


        self.verticalLayout_8.addLayout(self.horizontalLayout_233)

        self.Tabelas_8.addTab(self.widget_3, "")
        self.Pages.addWidget(self.pg_tabhistorico)

        self.verticalLayout.addWidget(self.Pages)

        MainWindow.setCentralWidget(self.centralwidget)
        QWidget.setTabOrder(self.Tabelas, self.Tabelas_5)
        QWidget.setTabOrder(self.Tabelas_5, self.txt_modelo)
        QWidget.setTabOrder(self.txt_modelo, self.txt_placa_5)
        QWidget.setTabOrder(self.txt_placa_5, self.btn_cadastrarveiculo)
        QWidget.setTabOrder(self.btn_cadastrarveiculo, self.txt_file)
        QWidget.setTabOrder(self.txt_file, self.btn_pesquisar)
        QWidget.setTabOrder(self.btn_pesquisar, self.tw_listaveiculos)
        QWidget.setTabOrder(self.tw_listaveiculos, self.txt_nome)
        QWidget.setTabOrder(self.txt_nome, self.num_cpf)
        QWidget.setTabOrder(self.num_cpf, self.txt_email)
        QWidget.setTabOrder(self.txt_email, self.num_telefone)
        QWidget.setTabOrder(self.num_telefone, self.btn_cadastrar)
        QWidget.setTabOrder(self.btn_cadastrar, self.txt_file_2)
        QWidget.setTabOrder(self.txt_file_2, self.btn_pesquisar_2)
        QWidget.setTabOrder(self.btn_pesquisar_2, self.tw_cdcliente)
        QWidget.setTabOrder(self.tw_cdcliente, self.Tabelas_6)
        QWidget.setTabOrder(self.Tabelas_6, self.vlr_totallocacao)
        QWidget.setTabOrder(self.vlr_totallocacao, self.btn_cadastrar_2)
        QWidget.setTabOrder(self.btn_cadastrar_2, self.txt_file_3)
        QWidget.setTabOrder(self.txt_file_3, self.btn_pesquisar_3)
        QWidget.setTabOrder(self.btn_pesquisar_3, self.tw_cdlocacao)

        self.retranslateUi(MainWindow)

        self.Pages.setCurrentIndex(5)
        self.Tabelas_5.setCurrentIndex(0)
        self.Tabelas.setCurrentIndex(0)
        self.Tabelas_6.setCurrentIndex(0)
        self.Tabelas_7.setCurrentIndex(0)
        self.Tabelas_8.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btn_cliente.setText(QCoreApplication.translate("MainWindow", u"Cliente", None))
        self.btn_veiculo.setText(QCoreApplication.translate("MainWindow", u"Ve\u00edculo", None))
        self.btn_locacao.setText(QCoreApplication.translate("MainWindow", u"Loca\u00e7\u00e3o", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Devolu\u00e7\u00e3o", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Hist\u00f3rico de Loca\u00e7\u00f5es", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:72pt; font-weight:600; color:#00007f;\">Let's Rent</span></p><p align=\"center\"><span style=\" font-size:48pt; font-weight:600; color:#00007f;\">Locadora de ve\u00edculos</span></p></body></html>", None))
        self.label_145.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#00007f;\">Cadastrar Ve\u00edculo</span></p></body></html>", None))
        self.label_151.setText(QCoreApplication.translate("MainWindow", u"Modelo:", None))
        self.txt_modelo.setInputMask(QCoreApplication.translate("MainWindow", u"000000000000000000000000000000", None))
        self.label_152.setText(QCoreApplication.translate("MainWindow", u"Valor di\u00e1ria:", None))
        self.label_144.setText(QCoreApplication.translate("MainWindow", u"Placa:", None))
        self.label_147.setText(QCoreApplication.translate("MainWindow", u"Ano:", None))
        self.cp_anoveiculo.setInputMask(QCoreApplication.translate("MainWindow", u"0000", None))
        self.label_154.setText(QCoreApplication.translate("MainWindow", u"Categoria:", None))
        self.comboBox_categoria.setItemText(0, QCoreApplication.translate("MainWindow", u"Carro", None))
        self.comboBox_categoria.setItemText(1, QCoreApplication.translate("MainWindow", u"Moto", None))
        self.comboBox_categoria.setItemText(2, QCoreApplication.translate("MainWindow", u"Van", None))
        self.comboBox_categoria.setItemText(3, QCoreApplication.translate("MainWindow", u"\u00d4nibus", None))
        self.comboBox_categoria.setItemText(4, QCoreApplication.translate("MainWindow", u"Caminh\u00e3o", None))

        self.label_153.setText(QCoreApplication.translate("MainWindow", u"Marca:", None))
        self.comboBox_marca.setItemText(0, QCoreApplication.translate("MainWindow", u"Ford", None))
        self.comboBox_marca.setItemText(1, QCoreApplication.translate("MainWindow", u"Fiat", None))
        self.comboBox_marca.setItemText(2, QCoreApplication.translate("MainWindow", u"Volkwagem", None))
        self.comboBox_marca.setItemText(3, QCoreApplication.translate("MainWindow", u"Chevrolet ", None))
        self.comboBox_marca.setItemText(4, QCoreApplication.translate("MainWindow", u"Honda", None))
        self.comboBox_marca.setItemText(5, QCoreApplication.translate("MainWindow", u"Renault", None))
        self.comboBox_marca.setItemText(6, QCoreApplication.translate("MainWindow", u"Jeep", None))
        self.comboBox_marca.setItemText(7, QCoreApplication.translate("MainWindow", u"Nissan", None))

        self.label_4.setText("")
        self.label_149.setText("")
        self.btn_cadastrarveiculo.setText(QCoreApplication.translate("MainWindow", u"Cadastrar", None))
        self.label_150.setText("")
        self.label_2.setText("")
        self.Tabelas_5.setTabText(self.Tabelas_5.indexOf(self.widget), QCoreApplication.translate("MainWindow", u"Cadastro de Ve\u00edculos", None))
        self.btn_pesquisar.setText(QCoreApplication.translate("MainWindow", u"Pesquisar", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:12pt; font-weight:600;\">Lista Ve\u00edculos</span></p></body></html>", None))
        ___qtreewidgetitem = self.tw_listaveiculos.headerItem()
        ___qtreewidgetitem.setText(5, QCoreApplication.translate("MainWindow", u"Valor di\u00e1ria", None));
        ___qtreewidgetitem.setText(4, QCoreApplication.translate("MainWindow", u"Categoria", None));
        ___qtreewidgetitem.setText(3, QCoreApplication.translate("MainWindow", u"Placa", None));
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("MainWindow", u"Ano", None));
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("MainWindow", u"Marca", None));
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("MainWindow", u"Modelo", None));
        self.Tabelas_5.setTabText(self.Tabelas_5.indexOf(self.widget1), QCoreApplication.translate("MainWindow", u"Lista  Veiculos ", None))
        self.label_98.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#00007f;\">Cadastrar Cliente</span></p></body></html>", None))
        self.label_137.setText(QCoreApplication.translate("MainWindow", u"Nome:", None))
        self.txt_nome.setInputMask(QCoreApplication.translate("MainWindow", u"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", None))
        self.label_138.setText(QCoreApplication.translate("MainWindow", u"CPF:", None))
        self.num_cpf.setInputMask(QCoreApplication.translate("MainWindow", u"000.000.000-00", None))
        self.num_cpf.setText(QCoreApplication.translate("MainWindow", u"..-", None))
        self.label_139.setText(QCoreApplication.translate("MainWindow", u"E-mail:", None))
        self.label_141.setText(QCoreApplication.translate("MainWindow", u"Telefone:", None))
        self.num_telefone.setInputMask(QCoreApplication.translate("MainWindow", u"(00)00000-0000", None))
        self.num_telefone.setText(QCoreApplication.translate("MainWindow", u"()-", None))
        self.label_260.setText("")
        self.label_142.setText("")
        self.btn_cadastrar.setText(QCoreApplication.translate("MainWindow", u"Cadastrar", None))
        self.label_143.setText("")
        self.Tabelas.setTabText(self.Tabelas.indexOf(self.widget2), QCoreApplication.translate("MainWindow", u"Cadastro de Clientes", None))
        self.btn_pesquisar_2.setText(QCoreApplication.translate("MainWindow", u"Pesquisar", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:10pt; font-weight:600;\">Cadastro de Cliente</span></p></body></html>", None))
        ___qtreewidgetitem1 = self.tw_cdcliente.headerItem()
        ___qtreewidgetitem1.setText(3, QCoreApplication.translate("MainWindow", u"Telefone", None));
        ___qtreewidgetitem1.setText(2, QCoreApplication.translate("MainWindow", u"E-mail", None));
        ___qtreewidgetitem1.setText(1, QCoreApplication.translate("MainWindow", u"CPF", None));
        ___qtreewidgetitem1.setText(0, QCoreApplication.translate("MainWindow", u"Nome", None));
        self.Tabelas.setTabText(self.Tabelas.indexOf(self.widget3), QCoreApplication.translate("MainWindow", u"Lista Clientes", None))
        self.label_170.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#00007f;\">Cadastro de loca\u00e7\u00e3o do Ve\u00edculo</span></p></body></html>", None))
        self.label_257.setText(QCoreApplication.translate("MainWindow", u"CPF do cliente:", None))
        self.num_cpf_2.setInputMask(QCoreApplication.translate("MainWindow", u"000.000.000-00", None))
        self.label_256.setText(QCoreApplication.translate("MainWindow", u"Placa do ve\u00edculo:", None))
        self.txt_placaveiculo_2.setInputMask("")
        self.label_237.setText(QCoreApplication.translate("MainWindow", u"Data retirada:", None))
        self.dt_dataretirada.setInputMask(QCoreApplication.translate("MainWindow", u"00/00/0000", None))
        self.label_246.setText(QCoreApplication.translate("MainWindow", u"Dias alugados:", None))
        self.num_diasalugados.setInputMask(QCoreApplication.translate("MainWindow", u"000", None))
        self.label_244.setText(QCoreApplication.translate("MainWindow", u"Data devolu\u00e7\u00e3o prevista:", None))
        self.label_250.setText(QCoreApplication.translate("MainWindow", u"Valor da Loca\u00e7\u00e3o:", None))
        self.vlr_totallocacao.setInputMask("")
        self.label_258.setText("")
        self.label_245.setText("")
        self.label_251.setText("")
        self.btn_cadastrar_2.setText(QCoreApplication.translate("MainWindow", u"Cadastrar", None))
        self.label_252.setText("")
        self.Tabelas_6.setTabText(self.Tabelas_6.indexOf(self.widget4), QCoreApplication.translate("MainWindow", u"Cadastro Locat\u00e1rio", None))
        self.btn_pesquisar_3.setText(QCoreApplication.translate("MainWindow", u"Pesquisar", None))
        self.label_163.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:10pt; font-weight:600;\">Cadastro de Loca\u00e7\u00e3o</span></p></body></html>", None))
        ___qtreewidgetitem2 = self.tw_cdlocacao.headerItem()
        ___qtreewidgetitem2.setText(3, QCoreApplication.translate("MainWindow", u"Valor da loca\u00e7\u00e3o", None));
        ___qtreewidgetitem2.setText(2, QCoreApplication.translate("MainWindow", u"Data devolu\u00e7\u00e3o prevista", None));
        ___qtreewidgetitem2.setText(1, QCoreApplication.translate("MainWindow", u"Dias alugados", None));
        ___qtreewidgetitem2.setText(0, QCoreApplication.translate("MainWindow", u"Data retirada", None));
        self.Tabelas_6.setTabText(self.Tabelas_6.indexOf(self.widget5), QCoreApplication.translate("MainWindow", u"Lista loca\u00e7\u00f5es", None))
        self.label_171.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#00007f;\">Devolu\u00e7\u00e3o de Ve\u00edculo</span></p></body></html>", None))
        self.cp_datadevolucao.setText(QCoreApplication.translate("MainWindow", u"Data de devolu\u00e7\u00e3o:", None))
        self.lineEdit.setInputMask(QCoreApplication.translate("MainWindow", u"00/00/0000", None))
        self.label_247.setText(QCoreApplication.translate("MainWindow", u"CPF cliente:", None))
        self.num_cpfcliente.setInputMask(QCoreApplication.translate("MainWindow", u"000.000.000-00", None))
        self.label_253.setText(QCoreApplication.translate("MainWindow", u"Placa do Ve\u00edculo:", None))
        self.txt_placaveiculo.setInputMask("")
        self.label_249.setText("")
        self.label_254.setText("")
        self.btn_registrar.setText(QCoreApplication.translate("MainWindow", u"Registrar", None))
        self.label_255.setText("")
        self.Tabelas_7.setTabText(self.Tabelas_7.indexOf(self.widget_2), QCoreApplication.translate("MainWindow", u"Devolu\u00e7\u00e3o de Ve\u00edculo", None))
        self.label_172.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"center\"><span style=\" font-size:16pt; font-weight:600; color:#00007f;\">Hist\u00f3rico de Loca\u00e7\u00f5es</span></p></body></html>", None))
        self.cp_periodolocacao.setText(QCoreApplication.translate("MainWindow", u"Per\u00edodo de Loca\u00e7\u00e3o:", None))
        self.dt_datalocacaoinicial.setInputMask(QCoreApplication.translate("MainWindow", u"00/00/0000", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"\u00e0", None))
        self.dt_datafinal.setInputMask(QCoreApplication.translate("MainWindow", u"00/00/0000", None))
        self.label_248.setText(QCoreApplication.translate("MainWindow", u"CPF cliente:", None))
        self.num_cpfcliente_2.setInputMask(QCoreApplication.translate("MainWindow", u"000.000.000-00", None))
        self.cp_buscar.setText("")
        self.btn_buscar.setText(QCoreApplication.translate("MainWindow", u"Buscar", None))
        self.label_259.setText("")
        self.Tabelas_8.setTabText(self.Tabelas_8.indexOf(self.widget_3), QCoreApplication.translate("MainWindow", u"Hist\u00f3rico de Loca\u00e7\u00f5es", None))
    # retranslateUi

