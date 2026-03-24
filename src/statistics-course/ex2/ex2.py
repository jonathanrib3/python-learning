import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import seaborn as sb
import matplotlib.pyplot as plt
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import TomekLinks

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

smote = SMOTE(sampling_strategy='minority')
tomek_links = TomekLinks(sampling_strategy='majority')
x_undersampled, y_undersampled = tomek_links.fit_resample(x_train, y_train)
x_oversampled, y_oversampled = smote.fit_resample(x_train, y_train)
x_train_oversampled, x_test_oversampled, y_train_oversampled, y_test_oversampled = train_test_split(x_oversampled, y_oversampled, test_size = 0.2, stratify=y_oversampled)
x_train_undersampled, x_test_undersampled, y_train_undersampled, y_test_undersampled = train_test_split(x_undersampled, y_undersampled, test_size = 0.2, stratify=y_undersampled)

# Treinando o modelo de classificação usando árvore de decisão com forest random generator
model_without_oversampling = RandomForestClassifier(n_estimators=256, random_state=42)
model_with_oversampling = RandomForestClassifier(n_estimators=256, random_state=42)
model_with_undersampling = RandomForestClassifier(n_estimators=256, random_state=42)
model_without_oversampling.fit(x_train, y_train)
model_with_oversampling.fit(x_train_oversampled, y_train_oversampled)
model_with_undersampling.fit(x_train_undersampled, y_train_undersampled)

# Realizando previsões com os dados de teste
model_without_oversampling_predictions = model_without_oversampling.predict(x_test)
model_with_oversampling_predictions = model_with_oversampling.predict(x_test_oversampled)
model_with_undersampling_predictions = model_with_undersampling.predict(x_test_undersampled)

# Calculando as matrizes de confusão para ambos os modelos
model_without_oversampling_cf = confusion_matrix(y_test, model_without_oversampling_predictions)
model_with_oversampling_cf = confusion_matrix(y_test_oversampled, model_with_oversampling_predictions)
model_with_undersampling_cf = confusion_matrix(y_test_undersampled, model_with_undersampling_predictions)

# Calculando a taxa ou score de acurácia das previsões feitas com base nos rótulos de teste
print("Acurácia sem over ou undersampling:", accuracy_score(y_test, model_without_oversampling_predictions))
print("Acurácia com oversampling:", accuracy_score(y_test_oversampled, model_with_oversampling_predictions))
print("Acurácia com undersampling:", accuracy_score(y_test_undersampled, model_with_undersampling_predictions))
print("Matriz de confusão sem over ou undersampling:\n", model_without_oversampling_cf)
print("Matriz de confusão com oversampling:\n", model_with_oversampling_cf)
print("Matriz de confusão com undersampling:\n", model_with_undersampling_cf)

#plt.show()
