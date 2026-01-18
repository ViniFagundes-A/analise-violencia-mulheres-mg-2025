import pandas as pd
import matplotlib.pyplot as plt

#Caminho dos dados tratados 
caminho_dados = "Data/processed/dados_violencia_mulheres_2025_tratado.csv"

#leitura dos dados/colocar sep para ele ler o ; ele ler padrao , 
dados = pd.read_csv (caminho_dados, sep = ";")

#Contagem de linhas 
total_de_casos = dados.shape[0]

#Mostrar o resultado 
#1º
print(f"Total de crimes no ano de 2025 foi : {total_de_casos} casos ")

#Mostrar colunas que tem nos dados 
print(dados.columns) 

#Contagem de casos por mes e size ler quantidade de linhas 
casos_por_mes = dados.groupby("mes").size().sort_index()

#Mostrar os casos por mes 
#2º
print(casos_por_mes)

#Comandos agrupados para extrair media de idade das vitimas/ usando uma condiçao de True ou false 
#E uma funçao de contagem em media ! 
dados_idade = dados[(dados["nu_idade_n"] >= 0) & (dados["nu_idade_n"] <=120)]
idade_media = dados_idade["nu_idade_n"].mean()

#2º
#Grafico de Registro de casos por mes 

#Faça um grafico 
plt.figure()
#Faca o grafico em linhas e puxe informaçoes desses dados 
plt.plot(casos_por_mes.index,casos_por_mes.values,marker="o")
#Titulo de grafico 
plt.title('Casos registrados por mês em 2025') 
#Nome do eixo X 
plt.xlabel('Mês')
#Nome do eixo Y 
plt.ylabel('Número de casos')

plt.savefig('graficos/01_casos_por_mes.png', dpi=300, bbox_inches='tight')

#Mostre a figura 
plt.show() 


#3ºMostrar a medida de idade das vítimas
print(f'A idade media das vítimas é :  {idade_media:.2f} anos ')

# Quantos Dados foram validado 
print(f'Registros com idades válidas : {dados_idade.shape[0]} de {dados.shape[0]}')


#4º
#Corta 
bins = list(range(0, 121, 10)) 
#Nome da Faixas 
labels = [f'{i}-{i+9}' for i in range (0, 120, 10)]
#Agrupamentos de dados para extrair informaçoes 
dados_idade['faixa_etaria'] = pd.cut(dados_idade['nu_idade_n'], bins =bins ,labels=labels , right = False)

#faz a contagem de valores por faixa 
casos_por_faixa = dados_idade["faixa_etaria"].value_counts().sort_index()

#Mostre os valores 
print(f'Contagem da faixa etária : {casos_por_faixa} ') 

#Grafico 

#faça um figura 
plt.figure()
#Faça um grafico em barra(bar), e puxe as informaçoes nos dados 
plt.bar(casos_por_faixa.index,casos_por_faixa.values,color=['gray','blue'])
#Titulo do grafico 
plt.title('Casos por faixa etária')
#titulo no eixo X 
plt.xlabel('faixa etária')
#titulo no eixo Y
plt.ylabel('Numero de casos')
#Girar os texto das faixa para nao ficarem sobrepostos
plt.xticks(rotation=45)

plt.savefig('graficos/02_casos_por_idade.png',dpi=300,bbox_inches='tight')
#Mostrar o grafico 
plt.show()



#5º
#Dados agrupados 
casos_com_frequecia = dados['id_mn_resi'].value_counts()
#Agrupamentos de dados para fazer o top 10 no grafico 
casos_top_10 = casos_com_frequecia.head(10)

#Mostrar o resultado os 10 primeiros 
print("Casos com mais frequência nos Municipios sao :")
print(casos_com_frequecia.head(10))

#Grafico 


#Mostrar grafico 
plt.figure()
#Faca grafico em barras desse dados 
plt.bar(casos_top_10.index.astype(str),casos_top_10.values)
#Titulo do grafico 
plt.title("Municipios com mais registros de violencia") 
#No eixo X 
plt.xlabel('Municipio (codigo)')
#No eixo Y 
plt.ylabel('Número de casos') 
#Nao deixa as informaçao sobrepor
plt.xticks(rotation=45)

plt.savefig('graficos/03_Municipios_com_mais_registros.png',dpi=300 ,bbox_inches='tight')
#Mostra a figura 
plt.show()


#6º

#Carregamentos de dados agrupádos 
casos_violencia_fisica = dados.groupby('viol_fisic').size()

#Mostrar resultado
print(casos_violencia_fisica)


#Grafico 

#Mostre a figura 
plt.figure()
#Faca um grafico em barras com essas informaçoes 
plt.bar(casos_violencia_fisica.index.astype(str),casos_violencia_fisica.values,color=['gray','blue'])
#Mostre esse titulo
plt.title('Casos com Violência Fisica')
#Mostre nesse Eixo x 
plt.xlabel("Violência fisica (0=Não | 1 Sim)")
#Nesse eixo Y 
plt.ylabel('Número de casos')

plt.savefig('graficos/04_Casos_com_violencia_fisica.png',dpi=300 , bbox_inches='tight')

#Mostre o grafico 
plt.show() 



#7º

#Conte apenas casos recorrentes igual a sim , linha por linha 

casos_recorrencia = dados[dados["out_vezes"].isin(["Sim", "Não"])]["out_vezes"].value_counts()

casos_recorrentes = casos_recorrencia.get("Sim", 0)

#conte quantos dados sao validos apenas com sim ou nao . 
total_validos = casos_recorrencia.sum()

#faca a porcetagem dos casos recorrentes com dados validos 
percentual_recorrencia = (casos_recorrentes / total_validos) * 100

#Mostrar os casos 
print(f'Casos com Recorrência (sim) : {casos_recorrentes}')

#Mostrar os casos 
print(f'Percentual de Recorrência : {percentual_recorrencia:.2f}%')


#Grafico 

plt.figure()
plt.bar(casos_recorrencia.index, casos_recorrencia.values,color= ['gray','blue'])
plt.title('Recorrência de violência')
plt.xlabel('A violência ocorreu outras vezes') 
plt.ylabel('Números de casos')

plt.savefig('graficos/05_Recorrencias_de_violencia.png',dpi=300,bbox_inches='tight')
plt.show() 



#8º

dados_autor_validos = dados[dados['autor_sexo'].isin(['Masculino','Feminino'])] 

contagem_autor = dados_autor_validos['autor_sexo'].value_counts()

porcentagem_autor = (contagem_autor / contagem_autor.sum())*100

print('Contagem por sexo de autor  :')
print(contagem_autor)

print('Percetual por sexo de autor  :') 
print(porcentagem_autor) 

#Grafico 

plt.figure()
plt.bar(contagem_autor.index,contagem_autor.values,color= ['gray','blue'])
plt.title('Sexo do autor da violência')
plt.xlabel('Sexo do autor')
plt.ylabel('Número de casos')
plt.savefig('graficos/06_Sexo_do_autor_da_violencia.png',dpi=300,bbox_inches='tight')
plt.show()


#9º

#Media de casos por dia em 2025

dias_do_ano = 365

media_de_casos_por_dia = total_de_casos / dias_do_ano

print(f'Média de casos por dia em 2025: {media_de_casos_por_dia:.2f}')


#Grafico 

#plt.figure()
plt.bar(['Casos por dia '],[media_de_casos_por_dia],color='gray')
plt.title('Número de medio de casos por dia')
plt.xlabel('Media diaria de casos de violencia em 2025')
plt.ylabel('Número médio de casos por dia')
plt.savefig('graficos/07_Media_de_casos_por_dia.png',dpi=100 , bbox_inches ='tight')
plt.show() 





