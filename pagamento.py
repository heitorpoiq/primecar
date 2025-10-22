from contrato import Contrato
from usuariobase import UsuarioBase

class Pagamento(Contrato, UsuarioBase):
    FORMAS_VALIDAS = ["Pix", "Cartão de Crédito", "Boleto"]
    STATUS_VALIDOS = ["Pendente", "Pago", "Cancelado"]

    def __init__(self, id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario, valor_contrato, prazo_contrato, id_contrato, descricao_contrato, forma_pagamento_contrato, status_contrato, documento_contrato, assinatura_contrato, id_pagamento, valor_pagamento, forma_pagamento, status_pagamento="Pendente"):

        super().__init__(id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario, valor_contrato, prazo_contrato, id_contrato, descricao_contrato, forma_pagamento_contrato,  status_contrato, documento_contrato, assinatura_contrato)

        self._id_pagamento = id_pagamento
        self._valor_pagamento = valor_pagamento
        self._forma_pagamento = forma_pagamento
        self._status_pagamento = status_pagamento

    @property
    def id_pagamento(self):
        return self._id_pagamento

    @id_pagamento.setter
    def id_pagamento(self, id_pagamento):
        self._id_pagamento = id_pagamento

    @property
    def valor_pagamento(self):
        return self._valor_pagamento

    @valor_pagamento.setter
    def valor_pagamento(self, valor_pagamento):
        if valor_pagamento < 0:
            raise ValueError("O valor do pagamento não pode ser negativo")
        self._valor_pagamento = valor_pagamento

    @property
    def forma_pagamento(self):
        return self._forma_pagamento

    @forma_pagamento.setter
    def forma_pagamento(self, forma_pagamento):
        if forma_pagamento not in self.FORMAS_VALIDAS:
            raise ValueError(f"Forma de pagamento inválida. Opções: {', '.join(self.FORMAS_VALIDAS)}")
        self._forma_pagamento = forma_pagamento

    @property
    def status_pagamento(self):
        return self._status_pagamento

    @status_pagamento.setter
    def status_pagamento(self, status_pagamento):
        if status_pagamento not in self.STATUS_VALIDOS:
            raise ValueError(f"Status inválido. Opções: {', '.join(self.STATUS_VALIDOS)}")
        self._status_pagamento = status_pagamento


    def processar_pagamento(self):
        if self._status_pagamento == "Pendente":
            self._status_pagamento = "Pago"
            print(f"Pagamento {self._id_pagamento} de R${self._valor_pagamento} realizado com sucesso via {self._forma_pagamento}.")
        else:
            print(f"Pagamento {self._id_pagamento} não pode ser processado. Status atual: {self._status_pagamento}")

    @classmethod #metodo responsavel por historico de pagamento do usuario.
    def historico_pagamentos(cls):
        if not cls._historico_pagamentos:
            print("Nenhum pagamento registrado ainda.")
            return

        print("\n--- HISTÓRICO DE PAGAMENTOS ---")
        for p in cls._historico_pagamentos:
            print(f"ID: {p._id_pagamento} | Valor: R${p._valor_pagamento} | Forma: {p._forma_pagamento} | Status: {p._status_pagamento}")
        print("-------------------------------\n")
