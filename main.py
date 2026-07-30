# Importando as classes filhas
# O main.py será responsável por conversar com o usuário pelo terminal

from paciente_particular import PacienteParticular
from paciente_convenio import PacienteConvenio

print()
print("========================================")
print("🏥 SISTEMA DE GESTÃO DE PACIENTES")
print("========================================")
print("Bem-vindo(a) ao sistema da clínica DIO!")
print("========================================")
print()

print("Escolha o tipo de paciente:")
print("1 - Paciente Particular")
print("2 - Paciente por Convênio")
print()

opcao = input("Digite a opção desejada: ")

# Primeiro validamos se a opção digitada existe no sistema
# Assim evitamos pedir os dados do paciente sem necessidade
if opcao != "1" and opcao != "2":
    print()
    print("========================================")
    print("❌ OPÇÃO INVÁLIDA")
    print("========================================")
    print("Reinicie o sistema e escolha 1 ou 2.")
    print("========================================")
    print()

else:
    # Coleta dos dados comuns a todos os pacientes
    # Esta parte só será executada se a opção for válida
    
    print()
    print("========================================")
    print("📋 CADASTRO DO PACIENTE")
    print("========================================")
    
    nome = input("Nome completo: ")
    data_nascimento = input("Data de nascimento (DD/MM/AAAA): ")
    cpf = input("CPF: ")
    telefone = input("Telefone: ")
    tipo_sanguineo = input("Tipo sanguíneo: ")
    numero_prontuario = input("Número do prontuário: ")

#  *****************PACIENTE PARTICULAR***************
if opcao == "1":
    print()
    print("========================================")
    print("💳 DADOS DE PAGAMENTO DO PACIENTE PARTICULAR")
    print("========================================")

    # Menu para escolher a forma de pagamento
    print()
    print("========================================")
    print("💳 FORMA DE PAGAMENTO")
    print("========================================")
    print("1 - Cartão")
    print("2 - Pix")
    print("3 - Dinheiro")
    print("4 - Outro")
    print()
    
    opcao_pagamento = input("Digite a opção desejada: ")

    if opcao_pagamento == "1":
        forma_pagamento = "Cartão"
    elif opcao_pagamento == "2":
        forma_pagamento = "Pix"
    elif opcao_pagamento == "3":
        forma_pagamento = "Dinheiro"
    elif opcao_pagamento == "4":
        forma_pagamento = input("Digite a forma de pagamento: ")
    else:
        forma_pagamento = "Forma de pagamento não informada"
        
    desconto_fidelidade = float(input("Desconto fidelidade (ex: 0.10 para 10%): "))

    # Criando o objeto Paciente Particular
    paciente = PacienteParticular(
        nome,
        data_nascimento,
        cpf,
        telefone,
        tipo_sanguineo,
        numero_prontuario,
        forma_pagamento,
        desconto_fidelidade
    )

    print()
    print("✅ Paciente particular cadastrado com sucesso!")

    # Exibindo informações
    resposta = input("Deseja exibir a ficha completa? (sim/nao): ").lower()

    if resposta == "sim":
        paciente.exibir_informacoes(True)
    else:
        paciente.exibir_informacoes(False)

    # Registrando atendimento
    print("Agora vamos registrar o atendimento.")
    print()

    # Menu para escolher o tipo de atendimento
    print()
    print("========================================")
    print("🩺 TIPO DE ATENDIMENTO")
    print("========================================")
    print("1 - Consulta")
    print("2 - Exame")
    print("3 - Retorno")
    print("4 - Procedimento")
    print("5 - Outro")
    print()
    
    opcao_atendimento = input("Digite a opção desejada: ")
    
    if opcao_atendimento == "1":
        tipo_atendimento = "Consulta"
    elif opcao_atendimento == "2":
        tipo_atendimento = "Exame"
    elif opcao_atendimento == "3":
        tipo_atendimento = "Retorno"
    elif opcao_atendimento == "4":
        tipo_atendimento = "Procedimento"
    elif opcao_atendimento == "5":
        tipo_atendimento = input("Digite o tipo de atendimento: ")
    else:
        tipo_atendimento = "Atendimento não informado"
    
    
    valor_consulta = float(input("Valor do atendimento: R$ "))

    urgencia = input("O atendimento teve taxa de urgência? (sim/nao): ").lower()

    if urgencia == "sim":
        taxa_urgencia = float(input("Valor da taxa de urgência: R$ "))
    else:
        taxa_urgencia = 0
        print("Sem taxa de urgência aplicada.")

    # Calculando o valor da consulta
    valor_final = paciente.calcular_valor_final(valor_consulta, taxa_urgencia)
    
    # Calculando o desconto também no main.py apenas para exibir no terminal
    # O desconto deve ser aplicado sobre o total com urgência, conforme correção do professor
    valor_total_antes_desconto = valor_consulta + taxa_urgencia
    desconto = desconto_fidelidade * valor_total_antes_desconto

    paciente.registrar_atendimento(tipo_atendimento, valor_final)

    print()
    print("========================================")
    print("💰 VALOR FINAL DO ATENDIMENTO")
    print("========================================")
    print("Paciente:", nome)
    print(f"Valor da consulta: R$ {valor_consulta:.2f}")
    print(f"Taxa de urgência: R$ {taxa_urgencia:.2f}")
    print(f"Desconto aplicado: R$ {desconto:.2f}")
    print(f"Valor final com desconto: R$ {valor_final:.2f}")
    print("========================================")
    print()


# *********************PACIENTE POR CONVÊNIO***********************
elif opcao == "2":
    print()
    print("========================================")
    print("🏥 DADOS DO PACIENTE POR CONVÊNIO")
    print("========================================")

    nome_convenio = input("Nome do convênio: ")
    numero_carteirinha = input("Número da carteirinha: ")

    # Criando o objeto Paciente Convenio
    paciente = PacienteConvenio(
        nome,
        data_nascimento,
        cpf,
        telefone,
        tipo_sanguineo,
        numero_prontuario,
        nome_convenio,
        numero_carteirinha
    )

    print()
    print("✅ Paciente por convênio cadastrado com sucesso!")

    # Exibindo informações
    resposta = input("Deseja exibir a ficha completa? (sim/nao): ").lower()

    if resposta == "sim":
        paciente.exibir_informacoes(True)
    else:
        paciente.exibir_informacoes(False)

    # Registrando atendimento
    print("Agora vamos registrar o atendimento.")
    print()

    # Menu para escolher o tipo de atendimento
    print()
    print("========================================")
    print("🩺 TIPO DE ATENDIMENTO")
    print("========================================")
    print("1 - Consulta")
    print("2 - Exame")
    print("3 - Retorno")
    print("4 - Procedimento")
    print("5 - Outro")
    print()
    
    opcao_atendimento = input("Digite a opção desejada: ")
    
    if opcao_atendimento == "1":
        tipo_atendimento = "Consulta"
    elif opcao_atendimento == "2":
        tipo_atendimento = "Exame"
    elif opcao_atendimento == "3":
        tipo_atendimento = "Retorno"
    elif opcao_atendimento == "4":
        tipo_atendimento = "Procedimento"
    elif opcao_atendimento == "5":
        tipo_atendimento = input("Digite o tipo de atendimento: ")
    else:
        tipo_atendimento = "Atendimento não informado"
    
    custo_atendimento = float(input("Custo do atendimento: R$ "))

    paciente.registrar_atendimento(tipo_atendimento, custo_atendimento)

    # Registrando autorização do convênio
    print()
    print("========================================")
    print("📝 ANÁLISE DO CONVÊNIO")
    print("========================================")
    
    autorizado = input("O procedimento foi autorizado pelo convênio? (sim/nao): ").lower()
    
    if autorizado == "sim":
        print()
        print("Escolha o procedimento autorizado:")
        print("1 - Consulta")
        print("2 - Exame")
        print("3 - Retorno")
        print("4 - Procedimento")
        print("5 - Outro")
        print()
        
        opcao_procedimento = input("Digite a opção desejada: ")
        
        if opcao_procedimento == "1":
            procedimento = "Consulta autorizada"
        elif opcao_procedimento == "2":
            procedimento = "Exame autorizado"
        elif opcao_procedimento == "3":
            procedimento = "Retorno autorizado"
        elif opcao_procedimento == "4":
            procedimento = "Procedimento autorizado"
        elif opcao_procedimento == "5":
            procedimento = input("Digite o procedimento autorizado: ")
        else:
            procedimento = "Procedimento autorizado não informado"
        
        valor_glosa = float(input("Valor da glosa (digite 0 se não houver): R$ "))
        
    else:
        procedimento = "Procedimento não autorizado"
        valor_glosa = float(input("Informe o valor não coberto pelo convênio: R$ "))
    
    paciente.registrar_autorizacao(procedimento, valor_glosa)