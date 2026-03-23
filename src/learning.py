# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# load_dotenv()
# api_key = os.getenv("OPENAI_API_KEY")

# numero_dias= 15
# numero_pessoas= 3
# atividade = "festa"
# prompt = f"Crie um roteiro de viagem de {numero_dias} dias, para uma família com {numero_pessoas} pessoas que gostam de {atividade}"
# print("-----------------------")

# print("-----------------------")

# client = OpenAI(api_key=api_key)

# response = client.chat.completions.create(

#   model="gpt-4.1",
#   messages=[
#     {
#       "role": "system",
#       "content": "Você é um assistente de roteiro de viagens"
#     },
#     {
#       "role": "user",
#       "content": prompt
#     }
#   ]
# )

test = ['1',2,3,4,5,2]

#print(test.remove(2))
#print(5 in test)
class Something:
  def __init__(self, attr1, attr2, attr3):
    self.attr1 = attr1
    self.attr2 = attr2
    self.attr3 = attr3
  
  def tostring(self):
    return f"attr1 == {self.attr1}\n attr2 == {self.attr2}\n attr3 == {self.attr3}"
  
  @staticmethod
  def configuresomethingspecial():
    return "something special was configured now"

class SomethingElse(Something):
  def __init__(self, attr1, attr2, attr3, attr4, attr5):
    self._attr4 = attr4
    self._attr5 = attr5
    super().__init__(attr1, attr2, attr3)

  @property
  def attr4(self):
    return self._attr4
  
  @property
  def attr5(self):
    return self._attr5
  
  def __str__(self):
    return f"attr1 == {self.attr1}\n attr2 == {self.attr2}\n attr3 == {self.attr3}\n attr4 == {self.attr4}\n attr5 == {self.attr5}" 
  
  @staticmethod
  def configuresomethingspecial():
    return "couldn't configure something special this time"


smt = Something(attr1 = "something1", attr2 = 123, attr3 = (1, '1', True))

print(smt.tostring())
print(Something.configuresomethingspecial())
smt.attr1 = "something else now"
print(smt.tostring())

smt2 = SomethingElse(attr1 = "something1", attr2 = 123, attr3 = (1, '1', True), attr4 = "new one", attr5 = "another new one")

print("is it Something? " + str(isinstance(smt2, Something)))
print("is it SomethingElse? " + str(isinstance(smt2, SomethingElse)))
print(smt2)
print(SomethingElse.configuresomethingspecial())

somefn = lambda x: x**8

print("somefn(2) = " + str(somefn(2)))  

try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Erro: divisão por zero.")

def decorador_saudacao(func):
  def wrapper(*args, **kwargs):
      print("Saudação!")
      return func(*args, **kwargs)
  return wrapper

@decorador_saudacao
def ola(nome):
    print(f"Olá, {nome}!")

ola("Mundo")

class GerenciadorDeContexto:
    def __enter__(self):
        print("Entrando no contexto.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Saindo do contexto.")

with GerenciadorDeContexto():
    print("Dentro do bloco with.")

