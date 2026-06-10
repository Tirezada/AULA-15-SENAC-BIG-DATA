import pandas as pd
import numpy as np 

#OBTENDO OS DADOS

try:
    
    print('Obtendo os dados...')
    url_data = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'
    
    #iso-8859-1 | utf-8 | latin1 | cp1252 -> encoding
    df_ocorrencias = pd.read_csv(url_data, sep=';', encoding='iso-8859-1')

    #DELIMITANDO AS VARIÁVEIS
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]
    #AGRUPANDO E QUANTIFICANDO
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)[['roubo_veiculo']].sum()
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=False)
    min = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=True)

    #print(df_roubo_veiculo)

except Exception as e:
    print(f'Erro ao obter os dados: {e}')

#OBTENDO INFORMAÇÕES
    
try:
    print('\nObtendo informações sobre roubo dos veículos...')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo']) #USANDO ARRAY PARA MELHORAR A PERFOMANCE, O ARRAY TEM UMA FACILIDADE MAIOR PARA TRABALHAR COM DADOS GRANDES
    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    distancia_media_mediana = abs(((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo) * 100)
    print('\nMedidas de Tendências Centrais:')
    print(40 * '=')
    print(f'\nMédia: {media_roubo_veiculo:.2f}\nMediana: {mediana_roubo_veiculo}\nDistância entre Média e Mediana: {distancia_media_mediana:.2f}%')
    

    #OBTENDO OS QUARTIS

    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)

    print('\nMedidas de Posição:')
    print(40 * '=')
    print(f'\nQ1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    
    #MENOS E MAIORES
    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]
    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]
    print('\nMunicípios com menos roubos:')
    print(40 * '=')
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo'))
    print('\nMunicípios com mais roubos:')
    print(40 * '=')
    print(df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=False))


    print(f'\nMunicípio com mais roubos: {df_roubo_veiculo.iloc[0, 0]}({df_roubo_veiculo.iloc[0, 1]}), {df_roubo_veiculo.iloc[1, 0]}({df_roubo_veiculo.iloc[1, 1]}), {df_roubo_veiculo.iloc[2, 0]}({df_roubo_veiculo.iloc[2, 1]})')
    print(f'Município com menos roubos: {min.iloc[0, 0]}({min.iloc[0, 1]}), {min.iloc[1, 0]}({min.iloc[1, 1]}), {min.iloc[2, 0]}({min.iloc[2, 1]})')
    print(f"\nRio de Janeiro representa {(df_roubo_veiculo.iloc[0, 1] / df_ocorrencias['roubo_veiculo'].sum()) * 100:.2f}% dos casos de roubo de veículos no Estado!")
    print(f"Duque de Caxias representa {(df_roubo_veiculo.iloc[1, 1] / df_ocorrencias['roubo_veiculo'].sum()) * 100:.2f}% dos casos de roubo de veículos no Estado!")
    print(f"São Gonçalo representa {(df_roubo_veiculo.iloc[2, 1] / df_ocorrencias['roubo_veiculo'].sum()) * 100:.2f}% dos casos de roubo de veículos no Estado!")

except Exception as e:
    print(e)