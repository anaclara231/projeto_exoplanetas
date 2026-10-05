# Etapa 1: Carrego as bibliotecas para ler os dados e fazer o gráfico.
import pandas as pd
import matplotlib.pyplot as plt

# Etapa 2: Indico o caminho do CSV salvo na minha pasta Downloads.
arquivo = "/Users/ana.ribeiro/Downloads/k2pandc_2026.09.08_13.25.42 (1).csv"

# Etapa 3: Leio o CSV e pulo as 133 linhas de comentários da NASA.
dados = pd.read_csv(arquivo, skiprows=133, low_memory=False)
print("Linhas do arquivo:", dados.shape[0])
print("Colunas do arquivo:", dados.shape[1])

# Etapa 4: Escolho a linha com os dados principais de cada objeto.
dados = dados[dados["default_flag"] == 1]

# Etapa 5: Mantenho candidatos e confirmados e escolho poucas colunas.
dados = dados[dados["disposition"].isin(["CANDIDATE", "CONFIRMED"])]
colunas = [
    "pl_name", "disposition", "pl_rade",
    "pl_orbper", "st_teff", "st_rad", "st_mass"
]
dados = dados[colunas]

# Etapa 6: Separo os confirmados dos candidatos.
confirmados = dados[dados["disposition"] == "CONFIRMED"]
candidatos = dados[dados["disposition"] == "CANDIDATE"]

# Etapa 7: Mostro a quantidade e as primeiras linhas de cada grupo.
print("\nQuantidade de confirmados:", len(confirmados))
print(confirmados.head())

print("\nQuantidade de candidatos:", len(candidatos))
print(candidatos.head())

# Etapa 8: Verifico os valores que estão faltando e resumo os números.
print("\nValores que estão faltando em cada coluna:")
print(dados.isna().sum())

print("\nResumo dos números:")
print(dados.describe())

# Etapa 9: Crio um gráfico para comparar candidatos e confirmados.
quantidade = dados["disposition"].value_counts()
quantidade.plot(kind="bar", color="steelblue")
plt.title("Candidatos e confirmados na base K2")
plt.xlabel("Situação no catálogo")
plt.ylabel("Quantidade de objetos")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("grafico_status.png")
plt.show()