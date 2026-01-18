
import pandas as pd 

dados = pd.read_csv (
    r'C:\Users\conne\Desktop\projeto-feminicidio\data_raw\dados_violencia_mulheres_2025.csv' ,sep=';') 


print(dados.head())
print(dados.shape)
print(dados.columns)
print(dados.info)

