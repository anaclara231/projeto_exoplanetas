# Projeto de exoplanetas

Projeto Aplicado I — Ana Clara Ribeiro
Link do video: https://www.youtube.com/watch?v=qmItcPYV-z0

## Objetivo
Quero estudar candidatos a Super-Terras usando a base K2 da NASA.
Neste primeiro passo, organizo os dados e conheço melhor o arquivo.

## Base que uso
Uso um CSV do NASA Exoplanet Archive, com 4.070 linhas e 130 colunas.
Salvo o arquivo na minha pasta Downloads. No código, indico este caminho:
  arquivo = "/Users/ana.ribeiro/Downloads/k2pandc_2026.09.08_13.25.42.csv"
Leio o arquivo direto do meu computador, sem usar um banco de dados.
Se eu mudar o nome ou a pasta do CSV, atualizo a variável arquivo.

## O que faço no código
Leio o CSV e pulo as 133 linhas de comentários da NASA.
Escolho uma linha por objeto, usando default_flag = 1.
Separo os confirmados dos candidatos.
Mostro as primeiras linhas, os valores que faltam e um resumo dos números.
Crio um gráfico e salvo a imagem como grafico_status.png.
Mantenho os nomes das colunas como estão no arquivo.
Escrevo os comentários.

## Como executo
Com o Python instalado, abro o terminal na pasta do código e rodo:
  python -m pip install pandas matplotlib
  python analise_inicial.py

## O que ainda não faço
Ainda não uso os confirmados para ensinar um modelo nem faço previsões sobre os candidatos. 
Também não preencho os valores que estão faltando.



