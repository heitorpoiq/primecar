from usuariobase import UsuarioBase
from abc import ABC

class Contratante(UsuarioBase, ABC):
    def __init__(self, id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario, carteira_motorista_contratante, data_nascimento_contratante):
        
        super().__init__(id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario)
        
       
        self._carteira_motorista_contratante_contratante = carteira_motorista_contratante
        self._data_nascimento = data_nascimento_contratante
        self._historico_alugueis_contratante = [] 
    
    @property
    def carteira_motorista_contratante(self):
        return self._carteira_motorista_contratante
    @carteira_motorista_contratante.setter
    def carteira_motorista_contratante(self, carteira_motorista_contratante):
        self._carteira_motorista_contratante = carteira_motorista_contratante

    @property
    def data_nascimento_contratante(self):
        return self._data_nascimento_contratante
    @data_nascimento_contratante.setter
    def data_nascimento_contratante(self, data_nascimento_contratante):
        self._data_nascimento_contratante = data_nascimento_contratante

    
    @property
    def historico_alugueis_contratante(self):
        return self._historico_alugueis_contratante
    @historico_alugueis_contratante.setter
    def historico_alugueis_contratante(self, historico_alugueis_contratante):
        self.historico_alugueis_contratante = historico_alugueis_contratante
   
    def adicionar_aluguel(self, aluguel):
        self._historico_alugueis.append(aluguel)

   
    def eh_maior_idade(self):
        hoje = ABC.today()
        idade = hoje.year - self._data_nascimento.year - ((hoje.month, hoje.day) < (self._data_nascimento.month, self._data_nascimento.day))
        return idade >= 18

    
    def __str__(self):
        return f"Contratante: {self.nome_usuario}, CPF: {self.cpf_usuario}, CNH: {self.carteira_motorista}"
