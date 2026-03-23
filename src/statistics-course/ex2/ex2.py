import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import seaborn as sb
import matplotlib.pyplot as plt

# Carregando e limpando o dataset
dataset = pd.read_csv('src/statistics-course/ex2/data/csv_result-ebay_confianca_completo.csv')
validated_dataset = dataset.where(dataset.notna(), None)
bons = validated_dataset[validated_dataset["reputation"] == "Bom"]
ruins = validated_dataset[validated_dataset["reputation"] == "Ruim"]

# Separando os dados de testes e treino
x = validated_dataset.iloc[:, :73]
y = validated_dataset.iloc[:, 74]
x = pd.get_dummies(x, columns=['blacklist'])
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size = 0.2, stratify=y)

# Treinando o modelo de classificação usando árvore de decisão com forest random generator

modelo = RandomForestClassifier(n_estimators=256, random_state=42)
modelo.fit(x_train, y_train)

# Realizando previsões com os dados de teste
previsoes = modelo.predict(x_test)
previsoes_probabilidade = modelo.predict_proba(x_test)
# Calculando a taxa ou score de acurácia das previsões feitas com base nos rótulos de teste
print(accuracy_score(previsoes, y_test))
#print(log_loss(y_test, previsoes))
sb.heatmap(confusion_matrix(previsoes, y_test), annot=True)
plt.show()