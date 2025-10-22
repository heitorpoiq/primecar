from abc import ABC

class UsuarioBase(ABC):
    def __init__(self, id_usuario, nome_usuario, senha_usuario, email_usuario, contato_usuario, cpf_usuario, status_civil_usuario, rg_usuario, endereco_usuario, nacionalidade_usuario, profissao_usuario):
        self._id_usuario = id_usuario
        self._nome_usuario = nome_usuario
        self._senha_usuario = senha_usuario
        self._email_usuario = email_usuario
        self._contato_usuario = contato_usuario
        self._cpf_usuario = cpf_usuario
        self._status_civil_usuario = status_civil_usuario
        self._rg_usuario = rg_usuario
        self._endereco_usuario = endereco_usuario
        self._nacionalidade_usuario = nacionalidade_usuario
        self._profissao_usuario = profissao_usuario

    @property
    def id_usuario(self):
        return self._id_usuario
    @id_usuario.setter
    def id_usuario(self, id_usuario):
        self._id_usuario = id_usuario

    @property
    def nome_usuario(self):
        return self._nome_usuario
    @nome_usuario.setter
    def nome_usuario(self, nome_usuario):
        self._nome_usuario = nome_usuario

    @property
    def senha_usuario(self):
        return self._senha_usuario
    @senha_usuario.setter
    def senha_usuario(self, senha_usuario):
        self._senha_usuario = senha_usuario

    @property
    def email_usuario(self):
        return self._email_usuario
    @email_usuario.setter
    def email_usuario(self, email_usuario):
        self._email_usuario = email_usuario

    @property
    def contato_usuario(self):
        return self._contato_usuario
    @contato_usuario.setter
    def contato_usuario(self, contato_usuario):
        self._contato_usuario = contato_usuario

    @property
    def cpf_usuario(self):
        return self._cpf_usuario
    @cpf_usuario.setter
    def cpf_usuario(self, cpf_usuario):
        self._cpf_usuario = cpf_usuario

    @property
    def status_civil_usuario(self):
        return self._status_civil_usuario
    @status_civil_usuario.setter
    def status_civil_usuario(self, status_civil_usuario):
        self._status_civil_usuario = status_civil_usuario

    @property
    def rg_usuario(self):
        return self._rg_usuario
    @rg_usuario.setter
    def rg_usuario(self, rg_usuario):
        self._rg_usuario = rg_usuario

    @property
    def endereco_usuario(self):
        return self._endereco_usuario
    @endereco_usuario.setter
    def endereco_usuario(self, endereco_usuario):
        self._endereco_usuario = endereco_usuario

    @property
    def nacionalidade_usuario(self):
        return self._nacionalidade_usuario
    @nacionalidade_usuario.setter
    def nacionalidade_usuario(self, nacionalidade_usuario):
        self._nacionalidade_usuario = nacionalidade_usuario

    @property
    def profissao_usuario(self):
        return self._profissao_usuario
    @profissao_usuario.setter
    def profissao_usuario(self, profissao_usuario):
        self._profissao_usuario = profissao_usuario
