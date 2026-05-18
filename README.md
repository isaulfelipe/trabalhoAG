# Algoritmo Genético para Maximização Global na UFERSA

## Descrição do Projeto

Este projeto implementa um Algoritmo Genético Binário em Python, desenvolvido para a disciplina de Inteligência Artificial da UFERSA. O objetivo principal do algoritmo é encontrar o máximo global para a função matemática:

`f(x, y) = |e^(-x) - y^2 + 1| + 10^(-4)`

O intervalo de busca para ambas as variáveis `x` e `y` é de `[-10, 10]`, com uma precisão mínima exigida de `0.005`. Para garantir essa precisão, foi utilizada uma representação cromossômica de 12 bits para cada variável (totalizando 24 bits por indivíduo), onde o mapeamento de genótipo (binário) para fenótipo (real) obedece à equação de decodificação clássica.

O código foi projetado com foco em **Clean Code**, **manutenibilidade** e **segurança de tipos** (utilizando Type Hinting), garantindo excelente legibilidade e modularidade, além da completa ausência de variáveis globais e abreviações obscuras.

## Tecnologias e Ferramentas Utilizadas

*   **Python 3.x**: Linguagem de programação escolhida para a implementação do algoritmo.
*   **Biblioteca `math`**: Utilizada para operações matemáticas como exponenciação (`exp`) e cálculos absolutos.
*   **Biblioteca `random`**: Responsável pelas operações estocásticas do algoritmo, como geração da população inicial, seleção por roleta, probabilidade de cruzamento e mutação.
*   **Type Hinting (`typing`)**: Para garantir que as assinaturas das funções sejam seguras, claras e autodescritivas.

## Instruções para Configuração e Execução

Para garantir o funcionamento adequado do projeto sem interferir em outras dependências do seu sistema, recomenda-se fortemente o uso de um ambiente virtual (venv). Siga os passos abaixo:

### 1. Clonar o Repositório

Primeiramente, faça o clone do repositório oficial:

```bash
git clone https://github.com/isaulfelipe/trabalhoAG.git
cd trabalhoAG
```

### 2. Criar e Ativar o Ambiente Virtual

Crie um ambiente virtual chamado `venv`:

```bash
# No Linux / macOS
python3 -m venv venv
source venv/bin/activate

# No Windows
python -m venv venv
venv\Scripts\activate
```

*(Opcional: Caso deseje verificar a versão do Python ou instalar alguma dependência no futuro)*

### 3. Executar o Algoritmo Genético

Com o ambiente ativado e dentro da pasta do projeto, execute o script principal:

```bash
python main.py
```

Você verá a evolução das gerações impressa no terminal, juntamente com o melhor indivíduo e sua aptidão calculada ao final da execução.

### 4. Desativar o Ambiente Virtual

Quando terminar, basta digitar:

```bash
deactivate
```

---
**Disciplina**: Inteligência Artificial - UFERSA  
**Professor**: Danniel Cavalcante Lopes  
**Link Oficial do Repositório**: [https://github.com/isaulfelipe/trabalhoAG.git](https://github.com/isaulfelipe/trabalhoAG.git)
