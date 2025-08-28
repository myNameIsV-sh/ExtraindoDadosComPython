import pandas as pd
print("O arquivo está sendo convertido, aguarde um momento...")

df = pd.read_csv('microdados_ed_basica_2024.csv', encoding='mbcs', sep=';')

df_filtered = df[(df['CO_UF'] == 25) & (df['NO_UF'] == 'Paraíba')]

selected_columns = df_filtered[['NO_ENTIDADE', 'QT_MAT_BAS', 'CO_UF', 'NO_UF', 'NO_MUNICIPIO', 'NO_MESORREGIAO', 'NO_MICRORREGIAO']]
selected_columns.to_json('dados_extraidos.json', force_ascii=False, orient ='records', indent = 4)

print("O arquivo \"talvez\" tenha sido convertido...")