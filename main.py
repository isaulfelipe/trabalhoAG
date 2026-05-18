import math
import random
from typing import List, Tuple

def calcular_valor_real(cromossomo_binario: str, limite_inferior: float, limite_superior: float) -> float:
    """
    Decodifica um cromossomo binário (string de bits) em um valor real (float),
    respeitando os limites inferior e superior do intervalo.

    Parâmetros:
    - cromossomo_binario (str): A string representando os bits da variável.
    - limite_inferior (float): O menor valor possível que a variável pode assumir (-10).
    - limite_superior (float): O maior valor possível que a variável pode assumir (10).

    Retorno:
    - (float): O valor real mapeado a partir da string binária.
    """
    valor_decimal = int(cromossomo_binario, 2)
    quantidade_bits = len(cromossomo_binario)
    fator_conversao = (limite_superior - limite_inferior) / ((2 ** quantidade_bits) - 1)
    valor_real = limite_inferior + (fator_conversao * valor_decimal)
    return valor_real

def avaliar_aptidao(cromossomo_x: str, cromossomo_y: str) -> float:
    """
    Calcula a função de aptidão (fitness) para um determinado indivíduo representado
    pelos cromossomos de x e y. A função objetivo a ser maximizada é:
    f(x, y) = |e^(-x) - y^2 + 1| + 10^(-4)

    Parâmetros:
    - cromossomo_x (str): Representação binária (12 bits) da variável x.
    - cromossomo_y (str): Representação binária (12 bits) da variável y.

    Retorno:
    - (float): O valor de aptidão calculado da função.
    """
    valor_x = calcular_valor_real(cromossomo_x, -10.0, 10.0)
    valor_y = calcular_valor_real(cromossomo_y, -10.0, 10.0)
    
    try:
        exponencial = math.exp(-valor_x)
    except OverflowError:
        # Lida com casos de estouro numérico devido à exponencial de números grandes
        exponencial = float('inf')
        
    resultado_funcao = abs(exponencial - (valor_y ** 2) + 1) + (10 ** -4)
    return resultado_funcao

def inicializar_populacao(tamanho_populacao: int, tamanho_cromossomo: int) -> List[str]:
    """
    Gera uma população inicial de indivíduos de forma aleatória. Cada indivíduo 
    é representado por uma string de bits contendo x e y concatenados.

    Parâmetros:
    - tamanho_populacao (int): A quantidade de indivíduos que comporão a população.
    - tamanho_cromossomo (int): O tamanho total do cromossomo em bits (24 bits).

    Retorno:
    - (List[str]): Uma lista de strings, onde cada string é o cromossomo binário de um indivíduo.
    """
    populacao = []
    for _ in range(tamanho_populacao):
        individuo = "".join(random.choice(["0", "1"]) for _ in range(tamanho_cromossomo))
        populacao.append(individuo)
    return populacao

def selecao_por_roleta(populacao: List[str], valores_aptidao: List[float]) -> str:
    """
    Seleciona um indivíduo da população usando o método da roleta proporcional à aptidão.
    Indivíduos com maior aptidão têm maior probabilidade de serem escolhidos.

    Parâmetros:
    - populacao (List[str]): A lista contendo os cromossomos da população atual.
    - valores_aptidao (List[float]): A lista contendo os valores de aptidão correspondentes a cada indivíduo.

    Retorno:
    - (str): O cromossomo do indivíduo selecionado para reprodução.
    """
    soma_total_aptidao = sum(valores_aptidao)
    if soma_total_aptidao == 0:
        # Se a soma for zero, a escolha será puramente aleatória
        return random.choice(populacao)
        
    ponto_sorteado = random.uniform(0, soma_total_aptidao)
    soma_parcial = 0.0
    
    for indice, aptidao in enumerate(valores_aptidao):
        soma_parcial += aptidao
        if soma_parcial >= ponto_sorteado:
            return populacao[indice]
    
    return populacao[-1]

def realizar_cruzamento(pai_um: str, pai_dois: str, taxa_cruzamento: float) -> Tuple[str, str]:
    """
    Aplica o operador de cruzamento (crossover) de um ponto entre dois indivíduos pais,
    gerando dois novos indivíduos filhos.

    Parâmetros:
    - pai_um (str): O cromossomo do primeiro genitor.
    - pai_dois (str): O cromossomo do segundo genitor.
    - taxa_cruzamento (float): A probabilidade (0.0 a 1.0) do cruzamento ocorrer.

    Retorno:
    - (Tuple[str, str]): Uma tupla contendo os cromossomos dos dois filhos gerados (ou os próprios pais, se não houver cruzamento).
    """
    if random.random() <= taxa_cruzamento:
        ponto_corte = random.randint(1, len(pai_um) - 1)
        filho_um = pai_um[:ponto_corte] + pai_dois[ponto_corte:]
        filho_dois = pai_dois[:ponto_corte] + pai_um[ponto_corte:]
        return filho_um, filho_dois
    else:
        return pai_um, pai_dois

def aplicar_mutacao(individuo: str, taxa_mutacao: float) -> str:
    """
    Aplica o operador de mutação bit a bit em um indivíduo, invertendo o valor do bit
    se um valor aleatório sorteado for menor ou igual à taxa de mutação.

    Parâmetros:
    - individuo (str): O cromossomo a ser mutado.
    - taxa_mutacao (float): A probabilidade de mutação de cada bit individualmente (0.0 a 1.0).

    Retorno:
    - (str): O novo cromossomo após o processo de mutação.
    """
    individuo_mutado = ""
    for bit in individuo:
        if random.random() <= taxa_mutacao:
            novo_bit = "0" if bit == "1" else "1"
            individuo_mutado += novo_bit
        else:
            individuo_mutado += bit
    return individuo_mutado

def executar_algoritmo_genetico(
    tamanho_populacao: int = 100, 
    numero_geracoes: int = 500, 
    taxa_cruzamento: float = 0.8, 
    taxa_mutacao: float = 0.01
) -> None:
    """
    Função principal que orquestra a execução de todo o pipeline do Algoritmo Genético,
    desde a inicialização até o critério de parada (número de gerações). Imprime os resultados ao longo do processo.

    Parâmetros:
    - tamanho_populacao (int): O número de indivíduos mantidos a cada geração.
    - numero_geracoes (int): O número máximo de gerações/iterações do algoritmo.
    - taxa_cruzamento (float): A probabilidade de dois pais se reproduzirem gerando descendentes (crossover).
    - taxa_mutacao (float): A probabilidade de ocorrer alteração em um bit durante a mutação.

    Retorno:
    - (None): Esta função não retorna valores, apenas exibe no terminal o melhor indivíduo e sua aptidão.
    """
    tamanho_cromossomo_variavel = 12
    tamanho_cromossomo_total = tamanho_cromossomo_variavel * 2
    
    populacao = inicializar_populacao(tamanho_populacao, tamanho_cromossomo_total)
    
    melhor_aptidao_global = -1.0
    melhor_individuo_global = ""
    
    for geracao in range(numero_geracoes):
        valores_aptidao = []
        
        # Avaliação de Aptidão
        for individuo in populacao:
            cromossomo_x = individuo[:tamanho_cromossomo_variavel]
            cromossomo_y = individuo[tamanho_cromossomo_variavel:]
            
            aptidao_atual = avaliar_aptidao(cromossomo_x, cromossomo_y)
            valores_aptidao.append(aptidao_atual)
            
            # Atualiza o melhor indivíduo global se necessário
            if aptidao_atual > melhor_aptidao_global:
                melhor_aptidao_global = aptidao_atual
                melhor_individuo_global = individuo
                
        # Geração da nova população
        nova_populacao = []
        
        # Elitismo: preserva o melhor indivíduo
        nova_populacao.append(melhor_individuo_global)
        
        while len(nova_populacao) < tamanho_populacao:
            # Seleção
            pai_um = selecao_por_roleta(populacao, valores_aptidao)
            pai_dois = selecao_por_roleta(populacao, valores_aptidao)
            
            # Cruzamento
            filho_um, filho_dois = realizar_cruzamento(pai_um, pai_dois, taxa_cruzamento)
            
            # Mutação
            filho_um = aplicar_mutacao(filho_um, taxa_mutacao)
            filho_dois = aplicar_mutacao(filho_dois, taxa_mutacao)
            
            nova_populacao.append(filho_um)
            if len(nova_populacao) < tamanho_populacao:
                nova_populacao.append(filho_dois)
                
        populacao = nova_populacao
        
        # Impressão do progresso a cada 100 gerações
        if geracao % 100 == 0 or geracao == (numero_geracoes - 1):
            melhor_x_real = calcular_valor_real(melhor_individuo_global[:tamanho_cromossomo_variavel], -10.0, 10.0)
            melhor_y_real = calcular_valor_real(melhor_individuo_global[tamanho_cromossomo_variavel:], -10.0, 10.0)
            print(f"Geração {geracao:04d} -> Melhor Aptidão: {melhor_aptidao_global:.5f} | X: {melhor_x_real:.5f} | Y: {melhor_y_real:.5f}")

    print("\n[RESULTADO FINAL]")
    cromossomo_x_final = melhor_individuo_global[:tamanho_cromossomo_variavel]
    cromossomo_y_final = melhor_individuo_global[tamanho_cromossomo_variavel:]
    valor_x_final = calcular_valor_real(cromossomo_x_final, -10.0, 10.0)
    valor_y_final = calcular_valor_real(cromossomo_y_final, -10.0, 10.0)
    
    print(f"Melhor Indivíduo (Genótipo): {melhor_individuo_global}")
    print(f"Melhor X (Fenótipo): {valor_x_final:.5f}")
    print(f"Melhor Y (Fenótipo): {valor_y_final:.5f}")
    print(f"Maior Valor Encontrado para a Função: {melhor_aptidao_global:.5f}")

if __name__ == "__main__":
    executar_algoritmo_genetico(
        tamanho_populacao=100,
        numero_geracoes=500,
        taxa_cruzamento=0.85,
        taxa_mutacao=0.05
    )
