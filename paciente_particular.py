# Importando a classe Paciente
# PacienteParticular vai herdar os dados e métodos da classe Paciente
# Paciente particular:
# - herda os dados comuns
# - acrescenta forma de pagamento e desconto de fidelidade
# - calcula valor final da consulta
# - exibe informações específicas

from paciente import Paciente

# Classe filha
# Representa pacientes que pagam diretamente pelo atendimento

class PacienteParticular(Paciente):
    def __init__(self, nome, data_nascimento, cpf, telefone, tipo_sanguineo, numero_prontuario, forma_pagamento, desconto_fidelidade):
        
        # super() chama o construtor da classe Paciente
        # Assim reaproveitamos os atributos comuns de todo paciente
        super().__init__(nome, data_nascimento, cpf, telefone, tipo_sanguineo, numero_prontuario)

        # Atributos específicos do paciente particular
        self._forma_pagamento = forma_pagamento
        self._desconto_fidelidade = desconto_fidelidade

    def calcular_valor_final(self, valor_consulta, taxa_urgencia):
        # Método para calcular o valor final da consulta particular
        # Primeiro somamos o valor do atendimento com a taxa de urgência
        # Depois aplicamos o desconto sobre esse total

        valor_total = valor_consulta + taxa_urgencia
        desconto = self._desconto_fidelidade * valor_total
        valor_final = valor_total - desconto

        return valor_final
    
    def exibir_informacoes(self, detalhado):
        # Sobrescrita do método exibir_informacoes()
        # Primeiro chamamos o método da classe mãe
        # Depois acrescentamos os dados específicos do paciente particular

        super().exibir_informacoes(detalhado)

        print("💳 DADOS DO PACIENTE PARTICULAR")
        print("========================================")
        print("Forma de pagamento:", self._forma_pagamento)
        
        # Convertendo o desconto de decimal para porcentagem
        desconto_percentual = self._desconto_fidelidade * 100
        
        print(f"Desconto fidelidade: {desconto_percentual:.0f}%")
        print("========================================")
        print()