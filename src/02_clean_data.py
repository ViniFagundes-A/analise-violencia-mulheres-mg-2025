import pandas as pd 

#Carregamento de dados 
dados = pd.read_csv (
    r'C:\Users\conne\Desktop\projeto-feminicidio\Data\raw\dados_violencia_mulheres_2025.csv' ,sep=';')


#Tratamento de dados para formataçao em Data / Python entende esses dados como string 
dados ['dt_notific'] = pd.to_datetime(dados['dt_notific'], errors="coerce")

#Extraçao de mes e ano 
dados ["ano"] = dados["dt_notific"].dt.year
dados["mes"] = dados["dt_notific"].dt.month


#Tratamento de dados de texto para numero 
dados['nu_idade_n']= (dados['nu_idade_n'].astype(str).str.replace(',','.',regex=False))
dados ['nu_idade_n'] = pd.to_numeric(dados['nu_idade_n'], errors='coerce') 

#Mostra os dados tratados 
print(dados[['dt_notific','ano','mes']].head())

#Salva arquivo dos dados tratados 
dados.to_csv (
    "Data/processed/dados_violencia_mulheres_2025_tratado.csv",
    index=False , sep= ";")

print("arquivo tratado salvo : Data/processed/dados_violencia_mulheres_2025_tratado.csv")


