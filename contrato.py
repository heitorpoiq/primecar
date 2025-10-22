from usuariobase import UsuarioBase
from contratante import Contratante
from contratado import Contratado
from automovel import AutomovelBase

class Contrato(UsuarioBase, Contratante, Contratado, AutomovelBase):
    def __init__(self, id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario, valor_contrato, prazo_contrato, id_contrato, descricao_contrato, forma_pagamento_contrato, status_contrato, documento_contrato, assinatura_contrato):
        super().__init__(id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario)
        
        self._valor_contrato = valor_contrato
        self._prazo_contrato = prazo_contrato
        self._id_contrato = id_contrato
        self._descricao_contrato = descricao_contrato
        self._forma_pagamento_contrato = forma_pagamento_contrato
        self._status_contrato = status_contrato
        self._documento_contrato = documento_contrato
        self._assinatura_contrato = assinatura_contrato

    
    @property
    def valor_contrato(self):
        return self._valor_contrato
    @valor_contrato.setter
    def valor_contrato(self, valor_contrato):
        self._valor_contrato = valor_contrato

    @property
    def prazo_contrato(self):
        return self._prazo_contrato
    @prazo_contrato.setter
    def prazo_contrato(self, prazo_contrato):
        self._prazo_contrato = prazo_contrato

    @property
    def id_contrato(self):
        return self._id_contrato
    @id_contrato.setter
    def id_contrato(self, id_contrato):
        self._id_contrato = id_contrato

    @property
    def descricao_contrato(self):
        return self._descricao_contrato
    @descricao_contrato.setter
    def descricao_contrato(self, descricao_contrato):
        self._descricao_contrato = descricao_contrato

    @property
    def forma_pagamento_contrato(self):
        return self._forma_pagamento_contrato
    @forma_pagamento_contrato.setter
    def forma_pagamento_contrato(self, forma_pagamento_contrato):
        self._forma_pagamento_contrato = forma_pagamento_contrato

    @property
    def status_contrato(self):
        return self._status_contrato
    @status_contrato.setter
    def status_contrato(self, status_contrato):
        self._status_contrato = status_contrato

    @property
    def documento_contrato(self):
        return self._documento_contrato
    @documento_contrato.setter
    def documento_contrato(self, documento_contrato):
        self._documento_contrato = documento_contrato

    @property
    def assinatura_contrato(self):
        return self._assinatura_contrato
    @assinatura_contrato.setter
    def assinatura_contrato(self, assinatura_contrato):
        self._assinatura_contrato = assinatura_contrato