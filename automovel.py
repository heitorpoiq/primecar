from abc import ABC, abstractmethod
from usuariobase import UsuarioBase

class AutomovelBase(UsuarioBase, ABC):
    def __init__(self, automovel, modelo_automovel, marca_automovel, ano_modelo_automovel, placa_automovel, contratado_usuario):
        super().__init__(contratado_usuario)
        self.automovel = automovel
        self._modelo_automovel = modelo_automovel
        self._marca_automovel = marca_automovel
        self._ano_modelo_automovel = ano_modelo_automovel
        self._placa_automovel = placa_automovel

    @property
    def modelo_automovel(self):
        return self._modelo_automovel
    @modelo_automovel.setter
    def modelo_automovel(self, modelo_automovel):
        self._modelo_automovel = modelo_automovel

    @property
    def marca_automavel(self):
        return self._marca_automovel
    @marca_automavel.setter
    def marca_automovel(self, marca_automovel):
        self._marca_automovel = marca_automovel

    @property
    def ano_modelo_automovel(self):
        return self._ano_modelo_automovel
    @ano_modelo_automovel.setter
    def ano_modelo_automovel(self, ano_modelo_automovel):
        self._ano_modelo_automovel = ano_modelo_automovel

    @property
    def placa_automovel(self):
        return self._placa_automovel
    @placa_automovel.setter
    def placa_automovel(self, placa_automovel):
        self._placa_automovel = placa_automovel

    def Cadastrar_automovel(self):
        print("| --- CADASTRO DE AUTOMOVEL --- ")
        while True:
            print("|Qual automóvel deseja casdatrar?")
            self.automovel = input("|"). lower()
            if self.automovel not in ["carro", "moto", "ônibus", "van"]:
                print("|Automóvel não existente! Escolha uma opção válida.")

            else:
                break
        print("|Qual marca do automóvel?")
        self._marca_automovel = input("|")
        print("|Qual modelo do automóvel?")
        self._modelo_automovel = input("|")
        print("|Qual ano do automóvel?")
        self._ano_modelo_automovel = input("|")
        print("|Informe a placa do automóvel!")
        self._placa_automovel = input("|")
        print()

        while True:
            print(f"|O usuário {self._contratado_usuario}, deseja cadastrar o(a) {self.automovel} de modelo {self._modelo_automovel} do ano {self._ano_modelo_automovel}, com a placa {self._placa_automovel}")
            print("|[sim] ou [não]")
            confirmacao = input("|"). lower()
            if confirmacao == "sim":
                print(f"|O(A) {self.automovel} cadastrado com sucesso!")
                break
            elif confirmacao == "não":
                print("|Cadastro cancelado!")
                break
            else:
                print("|Resposta não válida!")

A1 = AutomovelBase("","","","","","Raisa Rodada")
A1.Cadastrar_automovel()