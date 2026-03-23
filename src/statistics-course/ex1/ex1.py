import pandas as pd
import random
dataset = pd.read_csv('src/statistics-course/ex1/data/credit_data.csv')

# Amostragem Aleatória Simples - implementação minha
# def amostragem_aleatoria_simples(amostras = 1000):
#   amostras_arr = []
#   populacao = len(dataset)
#   for i in range(amostras):
#     rand_amostra = random.randint(0, populacao - 1)
#     amostras_arr.append(dataset.iloc[rand_amostra])
#   return amostras_arr

def amostragem_sistematica(amostras = 10):
  amostras_arr = []
  populacao = len(dataset)
  eunsei = populacao // amostras
  random_index = random.randint(0, eunsei)
  amostras_arr.append(dataset.iloc[random_index])
  i = random_index
  while i < amostras:
    amostras_arr.append(dataset.iloc[i + eunsei])
    i+= eunsei


def amostragem_aleatoria_simples(amostras = 1000):
  return dataset.sample(amostras, random_state = 1)

amostras = amostragem_aleatoria_simples()
#print(amostras)
# print(amostras.shape)
# print(amostras.head())
# print(amostras.tail())

print("\n----------------------------------------------")

amostragem_sistematica()