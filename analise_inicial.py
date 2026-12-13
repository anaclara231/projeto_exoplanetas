# Etapa 1: Carrego as bibliotecas para trabalhar com os dados e criar o gráfico.
import pandas as pd
import matplotlib.pyplot as plt

# Etapa 2: Indico o caminho do CSV salvo na minha pasta Downloads.
arquivo = "/Users/ana.ribeiro/Downloads/k2pandc_2026.09.08_13.25.42 (1).csv"

# Etapa 3: Leio o CSV e pulo as 133 linhas de comentários da NASA.
dados = pd.read_csv(arquivo, skiprows=133, low_memory=False)

# Etapa 4: Mostro a quantidade de linhas e colunas do arquivo original.
print("Linhas do arquivo:", dados.shape[0])
print("Colunas do arquivo:", dados.shape[1])

# Etapa 5: Mantenho a linha com os dados principais de cada objeto.
dados = dados[dados["default_flag"] == 1]

# Etapa 6: Mantenho apenas os objetos candidatos e confirmados.
dados = dados[dados["disposition"].isin(["CANDIDATE", "CONFIRMED"])]

# Etapa 7: Escolho as colunas que vou usar na análise.
colunas = [
    "pl_name", "disposition", "pl_rade",
    "pl_orbper", "st_teff", "st_rad", "st_mass"
]

# Etapa 8: Mantenho apenas as colunas escolhidas.
dados = dados[colunas]

# Etapa 9: Separo os objetos confirmados dos candidatos.
confirmados = dados[dados["disposition"] == "CONFIRMED"]
candidatos = dados[dados["disposition"] == "CANDIDATE"]

# Etapa 10: Mostro a quantidade e as primeiras linhas dos confirmados.
print("\nQuantidade de confirmados:", len(confirmados))
print(confirmados.head())

# Etapa 11: Mostro a quantidade e as primeiras linhas dos candidatos.
print("\nQuantidade de candidatos:", len(candidatos))
print(candidatos.head())

# Etapa 12: Verifico quantos valores estão faltando em cada coluna.
print("\nValores que estão faltando em cada coluna:")
print(dados.isna().sum())

# Etapa 13: Mostro um resumo das colunas numéricas.
print("\nResumo dos números:")
print(dados.describe())

# Etapa 14: Conto quantos objetos existem em cada situação.
quantidade = dados["disposition"].value_counts()

# Etapa 15: Crio um gráfico de barras para comparar os dois grupos.
quantidade.plot(kind="bar", color="steelblue")
plt.title("Candidatos e confirmados na base K2")
plt.xlabel("Situação no catálogo")
plt.ylabel("Quantidade de objetos")
plt.xticks(rotation=0)
plt.tight_layout()

# Etapa 16: Salvo o gráfico como imagem e mostro na tela.
plt.savefig("grafico_status.png")
plt.show()
