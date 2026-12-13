# Classificação de candidatos a Super-Terras

Projeto Aplicado I — Universidade Presbiteriana Mackenzie  
**Autora:** Ana Clara Ribeiro

**Vídeo:** [Assista à apresentação da Etapa 4](https://www.youtube.com/watch?v=qmItcPYV-z0)

## Sobre o projeto

Neste projeto, estudo dados de exoplanetas da missão K2, da NASA. Exoplanetas são planetas que giram ao redor de estrelas fora do Sistema Solar.

O foco do estudo são as **Super-Terras**, planetas que, para este projeto, têm entre 1,25 e 2 vezes o raio da Terra.

A proposta é usar aprendizado de máquina para estimar quais candidatos podem ser Super-Terras. Essa estimativa poderá ajudar a indicar objetos para estudos futuros, mas não substitui a confirmação por observações astronômicas.

## Objetivo

Organizar e analisar os dados da missão K2 para, em uma próxima etapa, desenvolver um modelo que classifique candidatos como **Super-Terra** ou **não Super-Terra**.

Neste primeiro momento, o projeto se concentra na leitura, organização e análise inicial dos dados.

## Base de dados

Uso a base **K2 Planets and Candidates**, disponível no [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/).

O arquivo utilizado está no formato CSV e contém:

- **4.070 linhas e 130 colunas** no arquivo original;
- informações sobre planetas confirmados e candidatos;
- características dos planetas, das estrelas e dos sistemas observados.

A base é lida diretamente do meu computador. Nesta etapa, não utilizo um banco de dados.

### Principais colunas

| Coluna | Descrição |
| --- | --- |
| `pl_rade` | Raio do planeta em comparação com o raio da Terra |
| `pl_orbper` | Tempo, em dias, para o planeta dar uma volta na estrela |
| `st_teff` | Temperatura da estrela |
| `st_rad` | Raio da estrela em comparação com o raio do Sol |
| `st_mass` | Massa da estrela em comparação com a massa do Sol |
| `sy_dist` | Distância até o sistema |
| `disposition` | Situação do objeto, como candidato ou confirmado |
| `default_flag` | Indica o registro principal de cada objeto |

Mantenho os nomes originais das colunas para facilitar a consulta à documentação da NASA.

## O que já foi desenvolvido

No código de análise inicial, eu:

1. Leio o arquivo CSV, pulando as 133 linhas iniciais de comentários da NASA.
2. Seleciono os registros com `default_flag = 1` para manter uma linha por objeto.
3. Separo os planetas confirmados dos candidatos.
4. Exibo as primeiras linhas da base.
5. Verifico a quantidade de valores faltantes.
6. Apresento um resumo dos dados numéricos.
7. Crio um gráfico com a situação dos objetos e salvo a imagem como `grafico_status.png`.

## Tecnologias utilizadas

- **Python:** linguagem usada na análise.
- **Pandas:** leitura e organização dos dados.
- **Matplotlib:** criação do gráfico.

## Como executar

### 1. Baixe a base

Baixe o arquivo CSV da base **K2 Planets and Candidates** no NASA Exoplanet Archive e salve-o no seu computador.

### 2. Atualize o caminho do arquivo

No código `analise_inicial.py`, altere a variável `arquivo` para o local onde você salvou o CSV:

```python
arquivo = "/caminho/para/o/seu/arquivo.csv"
```

No meu computador, o caminho utilizado é:

```python
arquivo = "/Users/ana.ribeiro/Downloads/k2pandc_2026.09.08_13.25.42.csv"
```

Se o nome do arquivo ou a pasta forem alterados, atualize essa variável.

### 3. Instale as bibliotecas

Com o Python instalado, abra o terminal e execute:

```bash
python -m pip install pandas matplotlib
```

### 4. Execute a análise

No terminal, acesse a pasta onde está o arquivo `analise_inicial.py` e execute:

```bash
python analise_inicial.py
```

O código apresentará as informações da análise no terminal e salvará o gráfico com o nome `grafico_status.png`.

## Próximas etapas

Para avançar no projeto, pretendo:

1. Revisar os dados faltantes e os valores extremos.
2. Usar o raio dos planetas confirmados para definir quais são Super-Terras.
3. Separar os dados confirmados em conjuntos de treino e teste.
4. Preencher os valores faltantes das informações de entrada usando a mediana calculada nos dados de treino.
5. Treinar e avaliar um modelo **Random Forest**.
6. Aplicar o modelo aos candidatos para estimar quais podem ser Super-Terras.
7. Analisar quais características mais ajudam na classificação.

O raio do planeta será usado para definir a resposta dos exemplos confirmados, mas não será usado como informação de entrada do modelo.

## Situação atual

O projeto está na fase de **análise inicial**. Ainda não treinei o modelo, não fiz previsões para os candidatos e não preenchi os valores faltantes.
