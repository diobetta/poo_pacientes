# Importando a classe Paciente
# Paciente Convenio vai herdar dados e métodos da classe Paciente
# - é um Paciente
# - herda os dados comuns
# - acrescenta dados do convênio
# - registra autorização do plano
# - exibe informações específicas

from paciente import Paciente

# Classe filha
# Representa pacientes atendidos por plano de saúde / convênio

class PacienteConvenio(Paciente):
    def __init__(self, nome, data_nascimento, cpf, telefone, tipo_sanguineo, numero_prontuario, nome_convenio, numero_carteirinha):
        
        # super() chama o construtor da classe Paciente
        # Assim reaproveitamos os 6 atributos comuns de todo paciente
        super().__init__(nome, data_nascimento, cpf, telefone, tipo_sanguineo, numero_prontuario)

        # Atributos específicos do paciente de convênio
        self._nome_convenio = nome_convenio
        self._numero_carteirinha = numero_carteirinha

    def registrar_autorizacao(self, procedimento, valor_glosa=0):
        # Método para registrar/exibir uma autorização do convênio
        # procedimento = nome do procedimento autorizado
        # valor_glosa = é a quantia retida ou recusada por uma operadora de saúde no pagamento de um serviço faturado
        # Por padrão, se nenhum valor for informado, a glosa será 0

        print()
        print("========================================")
        print("🏥 AUTORIZAÇÃO DO CONVÊNIO REGISTRADA")
        print("========================================")
        print("Paciente:", self._nome)
        print("Convênio:", self._nome_convenio)
        print("Número da carteirinha:", self._numero_carteirinha)
        print("Procedimento:", procedimento)
        print(f"Valor da glosa: R$ {valor_glosa:.2f}")
        print("========================================")
        print()
    
    def exibir_informacoes(self, detalhado):
        # Sobrescrita do método exibir_informacoes()
        # Primeiro chamamos o método da classe mãe
        # Depois acrescentamos os dados específicos do paciente de convênio

        super().exibir_informacoes(detalhado)

        print("🏥 DADOS DO PACIENTE DE CONVÊNIO")
        print("========================================")
        print("Nome do convênio:", self._nome_convenio)
        print("Número da carteirinha:", self._numero_carteirinha)
        print("========================================")
        print()