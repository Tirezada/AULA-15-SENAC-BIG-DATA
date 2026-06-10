import pandas as pd
import numpy as np

#TENTANDO CONEXÃO
try:
    url_data = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'
    df_estelionato = pd.read_csv(url_data, sep=';', encoding='iso-8859-1')
except Exception as e:
    print(e)

try:
    #CRIANDO DATAFRAME
    df_mes_ano = df_estelionato[['mes_ano', 'estelionato']]
except Exception as e:
    print(e)

try:
    #JUNTANDO AS COLUNAS COM GROUPYBY
    df_mes_ano = df_mes_ano.groupby('mes_ano', as_index=False)['estelionato'].sum().sort_values(by='estelionato', ascending=False)
    array_df_mes_ano = np.array(df_mes_ano['estelionato'])
except Exception as e:
    print(e)

try:
    #QUARTIS DOS CASOS DE ESTELIONATO
    q1 = np.quantile(array_df_mes_ano, 0.25)
    q2 = np.quantile(array_df_mes_ano, 0.50)
    q3 = np.quantile(array_df_mes_ano, 0.75)
except Exception as e:
    print(e)

try:
    #SEPARANDO MÊS E ANO COM MAIS E MENOS CASOS DE ESTELIONATO
    df_mes_ano_maiores = df_mes_ano[df_mes_ano['estelionato'] > q3]
    df_mes_ano_menores = df_mes_ano[df_mes_ano['estelionato'] < q1].sort_values(by='estelionato', ascending=True)
    print('\nMês e Ano com mais Estelionatos:')
    print(40 * '=')
    print(df_mes_ano_maiores.head(50))
    print('\nMês e Ano com menos Estelionatos:')
    print(40 * '=')
    print(df_mes_ano_menores.head(50))
except Exception as e:
    print(e)

try:
    #ANALISANDO PADRÃO
    media_casos = np.mean(array_df_mes_ano)
    mediana_casos = np.median(array_df_mes_ano)
    distancia_media_mediana = abs(((media_casos - mediana_casos) / mediana_casos) * 100)
    print('\nAnálise de Posição:')
    print(40 * '=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    print(f'Média dos casos: {media_casos:.2f}')
    print(f'Mediana dos casos: {mediana_casos:.2f}')
    print(f'Distancia entre média e mediana: {distancia_media_mediana:.2f}%')
except Exception as e:
    print(e)

try:
    df_periodo_mes = df_estelionato[['mes', 'estelionato']]
    df_periodo_mes = df_periodo_mes.groupby('mes', as_index=False)['estelionato'].sum().sort_values(by='estelionato', ascending=False)
    print('\nMeses com mais Estelionatos:')
    print(40 * '=')
    print(df_periodo_mes)
except Exception as e:
    print(e)

try:
    df_periodo_ano = df_estelionato[['ano', 'estelionato']]
    df_periodo_ano = df_periodo_ano.groupby('ano', as_index=False)['estelionato'].sum().sort_values(by='estelionato', ascending=False)
    print('\nAno com mais Estelionatos:')
    print(40 * '=')
    print(df_periodo_ano)
except Exception as e:
    print(e)

df_2017m1 = df_mes_ano[df_mes_ano['mes_ano'] == '2017m01']
print(df_2017m1)
df_2017m = df_mes_ano[df_mes_ano['mes_ano'] == '2017m02']
print(df_2017m)
df_2017 = df_mes_ano[df_mes_ano['mes_ano'] == '2017m03']
print(df_2017)