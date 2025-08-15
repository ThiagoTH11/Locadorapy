class Dadoslocacao:
    locacoes = []

    def __init__(self, id_locacao, id_cliente, id_veiculo, data_retirada, data_devolucaoprevista, data_real, valor):
        self.id_locacao = id_locacao
        self.id_cliente = id_cliente
        self.id_veiculo = id_veiculo
        self.data_retirada = data_retirada
        self.data_devolucaoprevista = data_devolucaoprevista
        self.data_real = data_real
        self.valor = valor

        Dadoslocacao.locacoes.append(self)

    def __repr__(self):
        return (f"id_locacao={self.id_locacao}, id_cliente={self.id_cliente}, id_veiculo={self.id_veiculo}, "
                f"data_retirada={self.data_retirada}, data_devolucaoprevista={self.data_devolucaoprevista}, "
                f"data_real={self.data_real}, valor={self.valor}")

    @classmethod
    def listar_locacoes(cls):
        return cls.locacoes

    @classmethod
    def buscar_por_id(cls, id_locacao):
        for locacao in cls.locacoes:
            if locacao.id_locacao == id_locacao:
                return locacao
        return None

    def registrar_devolucao(self, data_real):
        self.data_real = data_real


locacao01 = Dadoslocacao(23, 23, 23, "11", "10", 11, 600)

locacoes = Dadoslocacao.listar_locacoes()
for locacao in locacoes:
    print(locacao)

locacao_encontrada = Dadoslocacao.buscar_por_id(23)
print(locacao_encontrada)

if locacao_encontrada:
    locacao_encontrada.registrar_devolucao("11")
    print("Após devolução:", locacao_encontrada)
