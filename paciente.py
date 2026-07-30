# Classe base, as outras classes irão depender de paciente. Aqui ficam os dados que todo paciente possui.
# Nome, data de nascimento, CPF, telefone, tipo sanguíneo, número do prontuário.
# Como se fosse uma ficha técnica/modelo de cadastro.

# Quando alguém chamar esse método, precisa informar:
# - tipo do atendimento
# - custo do atendimento

class Paciente:
    def __init__(self, nome, data_nascimento, cpf, telefone, tipo_sanguineo, numero_prontuario):
        # Dados / Atributos protegidos com _
        # O professor explicou isso como sinalização de encapsulamento

        self._nome = nome
        self._data_nascimento = data_nascimento
        self._cpf = cpf
        self._telefone = telefone
        self._tipo_sanguineo = tipo_sanguineo
        self._numero_prontuario = numero_prontuario

    def registrar_atendimento(self, tipo, custo):
        # Método para registrar/exibir um atendimento realizado pelo paciente (ação).
        # O tipo e o custo do atendimento serão enviados pelo main.py

        print()
        print("========================================")
        print("🩺 ATENDIMENTO REGISTRADO COM SUCESSO")
        print("========================================")
        print("Paciente:", self._nome) # Vem do paciente que já foi criado
        print("Tipo de atendimento:", tipo) # Vem quando chamamos o método
        print(f"Custo do atendimento: R$ {custo:.2f}") # Vem quando chamamos o método
        print("========================================")
        print()

    def exibir_informacoes(self, detalhado):
        # Método para exibir as informações do paciente
        # O valor de detalhado será enviado pelo main.py
        # Se detalhado for False > mostra apenas os dados principais
        # Se detalhado for True > mostra a ficha completa do paciente

        print()
        print("========================================")
        print("📋 FICHA DO PACIENTE")
        print("========================================")

        if detalhado == False:
            print("Nome: ", self._nome)
            print("Número do prontuário: ", self._numero_prontuario)
            print("Tipo sanguíneo: ", self._tipo_sanguineo)

        else:
            print("Nome: ", self._nome)
            print("Data de nascimento: ", self._data_nascimento)
            print("CPF: ", self._cpf)
            print("Telefone: ", self._telefone)
            print("Tipo sanguíneo: ", self._tipo_sanguineo)
            print("Número do prontuário: ", self._numero_prontuario)
        
        print("========================================")
        print()