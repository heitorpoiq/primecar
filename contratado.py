from abc import ABC, abstractmethod
from usuariobase import UsuarioBase

class Contratado(UsuarioBase, ABC):
    def __init__(self,  id_usuario, contratado_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario,cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario,CNH_contratado, cartao_credito_contratado):
        super().__init__(id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario)
        self._CNH_contratado = CNH_contratado
        self._cartao_credito_contratado = cartao_credito_contratado
        self._contratado_usuario = contratado_usuario
    
    @property
    def CNH_contratado(self):
        return self._CNH_contratado

    @CNH_contratado.setter
    def CNH_contratado(self, CNH_contratado):
        self._CNH_contratado = CNH_contratado


    @property
    def cartao_credito_contratado(self):
        return self._cartao_credito_contratado

    @cartao_credito_contratado.setter
    def cartao_credito_contratado(self, cartao_credito_contratado):
        self._cartao_credito_contratado = cartao_credito_contratado
        
    @property
    def contratado_usuario(self):
        return self._contratado_usuario

    @contratado_usuario.setter
    def contratado_usuario(self, contratado_usuario):
        self._contratado_usuario = contratado_usuario

    
    @abstractmethod
    def aceitar_locacao(self, id_automovel):
        pass
       
    @abstractmethod
    def recusar_locacao(self, id_automovel):
        pass