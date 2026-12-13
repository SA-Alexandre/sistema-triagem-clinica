
# SISTEMA DE TRIAGEM DA CLÍNICA VIDA+


# EXERCÍCIO 01: calcular o IMC do paciente
 
def calcular_imc(peso_kg: float, altura_m: float) -> float:
    """Calcula o IMC do paciente."""
    # Se o peso ou a altura forem zero ou negativos, a entrada é inválida
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    # Fórmula do IMC: peso dividido pela altura ao quadrado
    imc = peso_kg / (altura_m ** 2)

    # Devolve o IMC arredondado para 1 casa decimal
    return round(imc, 1)


# EXERCÍCIO 02: classificar o IMC e verificar o risco

def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple:
    """Classifica o IMC e devolve (classificacao, alerta)."""
    # Descobre a faixa do IMC, da menor para a maior
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25.0:
        classificacao = "Peso normal"
    elif imc < 30.0:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    # O alerta só existe se verificar_risco for True e o IMC for 30.0 ou mais
    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado"
    else:
        alerta = ""

    # Devolve os dois valores juntos (uma tupla)
    return classificacao, alerta


# EXERCÍCIO 03: emitir a ficha de triagem do paciente

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    """Imprime a ficha de triagem do paciente."""
    # Reaproveita as funções dos exercícios 01 e 02
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)

    # Imprime a ficha formatada
    print("====================================")
    print("      CLÍNICA VIDA+ — TRIAGEM")
    print("====================================")
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"Peso/Alt : {peso} kg / {altura} m")
    print("------------------------------------")
    print(f"IMC      : {imc}")

    # Se houver alerta, ele aparece ao lado da classificação
    if alerta != "":
        print(f"Classificação: {classificacao}  {alerta}")
    else:
        print(f"Classificação: {classificacao}")

    print("====================================")


# EXERCÍCIO 04: relatório diário da clínica

def calcular_imc_medio(lista_imcs: list) -> float:
    """Calcula a média dos IMCs da lista."""
    # Lista vazia: não há média para calcular
    if len(lista_imcs) == 0:
        return 0.0

    # Média = soma de todos os IMCs dividida pela quantidade
    media = sum(lista_imcs) / len(lista_imcs)
    return round(media, 1)


def contar_classificacoes(lista_imcs: list) -> tuple:
    """Conta quantos pacientes há em cada faixa de IMC."""
    # Contadores começam em zero
    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    # Para cada IMC da lista, descobre a faixa e soma 1 no contador certo
    for imc in lista_imcs:
        classificacao, alerta = classificar_imc(imc, verificar_risco=False)
        if classificacao == "Abaixo do peso":
            abaixo += 1
        elif classificacao == "Peso normal":
            normal += 1
        elif classificacao == "Sobrepeso":
            sobrepeso += 1
        else:
            obesidade += 1

    # Devolve os quatro contadores juntos (uma tupla)
    return abaixo, normal, sobrepeso, obesidade


def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list) -> None:
    """Imprime o relatório do turno."""
    # Cabeçalho do relatório
    print("╔══════════════════════════════════╗")
    print(f"║      RELATÓRIO — TURNO: {nome_unidade.upper()}     ║")
    print("╠══════════════════════════════════╣")

    # Se a lista estiver vazia, avisa e encerra o relatório
    if len(lista_imcs) == 0:
        print("  Nenhum paciente triado ainda.")
    else:
        # Reaproveita as outras funções para obter os números
        media = calcular_imc_medio(lista_imcs)
        abaixo, normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

        print(f"  Pacientes triados : {len(lista_imcs)}")
        print(f"  IMC médio         : {media}")
        print("  ───────────────────────────────")
        print(f"  Abaixo do peso    : {abaixo}")
        print(f"  Peso normal       : {normal}")
        print(f"  Sobrepeso         : {sobrepeso}")
        print(f"  Obesidade         : {obesidade}")

    # Rodapé do relatório
    print("╚══════════════════════════════════╝")



# EXERCÍCIO 05: sistema de priorização de atendimento

def verificar_pressao(sistolica: int, diastolica: int) -> str:
    """Classifica a pressão arterial."""
    # Testa da situação mais grave para a mais leve
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva"
    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão"
    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"
    else:
        return "Normal"


def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    """Define a prioridade de atendimento."""
    # Crise hipertensiva: atendimento urgente
    if classif_pressao == "Crise Hipertensiva":
        return "URGENTE"
    # Obesidade ou hipertensão: atendimento prioritario
    elif classif_imc == "Obesidade" or classif_pressao == "Hipertensão":
        return "Prioritário"
    # Nenhum dos casos acima: atendimento normal
    else:
        return "Normal"


def emitir_ficha_completa(nome: str, idade: int, peso: float, altura: float,
                          sistolica: int, diastolica: int) -> None:
    """Imprime a ficha completa com IMC, pressão e prioridade."""
    # Reaproveita todas as funções anteriores
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)
    pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classificacao, pressao)

    # Imprime a ficha completa
    print("====================================")
    print("      CLÍNICA VIDA+ — FICHA COMPLETA")
    print("====================================")
    print(f"Paciente   : {nome}")
    print(f"Idade      : {idade} anos")
    print(f"IMC        : {imc} — {classificacao}")

    # A linha de alerta só aparece se houver alerta
    if alerta != "":
        print(f"Alerta IMC : {alerta}")

    print(f"Pressão    : {sistolica}/{diastolica} mmHg — {pressao}")
    print("------------------------------------")
    print(f"PRIORIDADE : {prioridade}")
    print("====================================")


# TESTES: exemplos de uso pedidos pelo professor


# ----- Exercício 01 -----
imc = calcular_imc(70, 1.75)
print(f"IMC: {imc}")

imc2 = calcular_imc(95, 1.70)
print(f"IMC: {imc2}")

invalido = calcular_imc(-5, 1.70)
print(f"IMC: {invalido}")

print()

# ----- Exercício 02 -----
classif, alerta = classificar_imc(22.9)
print(f"{classif} {alerta}")

classif2, alerta2 = classificar_imc(32.9)
print(f"{classif2} {alerta2}")

classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{classif3} {alerta3}")

print()

# ----- Exercício 03 -----
emitir_ficha("Maria Souza", 34, 70, 1.75)
print()
emitir_ficha("João Pedro", 45, 95, 1.70)

print()

# ----- Exercício 04 -----
imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diario_clinica("Manhã", imcs_manha)

print()

relatorio_diario_clinica("Tarde", [])

print()

# ----- Exercício 05 -----
# Paciente com obesidade e pressão em crise
emitir_ficha_completa(
    nome="Carlos Andrade",
    idade=58,
    peso=95,
    altura=1.70,
    sistolica=185,
    diastolica=110
)
print()
# Paciente com indicadores normais
emitir_ficha_completa(
    nome="Beatriz Lima",
    idade=29,
    peso=60,
    altura=1.65,
    sistolica=118,
    diastolica=76
)


